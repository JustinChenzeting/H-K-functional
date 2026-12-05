"""Uniform site densities of complex pure Hubbard ground states; t=1."""
import argparse
import csv
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from time import monotonic

import numpy as np
from scipy import sparse
from scipy.linalg import eigh, svdvals
from scipy.optimize import least_squares
from scipy.sparse.linalg import eigsh


def graph(name):
    def adjacent(i, j):
        if name.startswith("C") and name[1:].isdigit():
            return (i-j) % vertices in (1, vertices-1)
        if "prism" in name:
            length = vertices // 2
            return (i % length == j % length or
                    (i//length == j//length and (i-j) % length in (1, length-1)))
        if name == "K4":
            return True
        if name == "K3,3":
            return i//3 != j//3
        if name == "cube":
            return (i ^ j).bit_count() == 1
        if name == "octahedron":
            return i//2 != j//2
        if name in ("Petersen", "L(K6)"):
            common = len(set(labels[i]) & set(labels[j]))
            return common == (0 if name == "Petersen" else 1)
        return abs(np.linalg.norm(labels[i]-labels[j]) - 2) < 1e-9

    vertices = {"C5": 5, "C6": 6, "tri-prism": 6, "pent-prism": 10, "K4": 4,
                "K3,3": 6, "cube": 8, "octahedron": 6, "Petersen": 10,
                "icosahedron": 12, "L(K6)": 15}[name]
    if name in ("Petersen", "L(K6)"):
        labels = list(combinations(range(5 if name == "Petersen" else 6), 2))
    if name == "icosahedron":
        phi = (1 + np.sqrt(5))/2
        labels = [np.roll([0, x, y*phi], r) for r in range(3) for x, y in product((-1,1), repeat=2)]
    adjacency = np.zeros((vertices, vertices), dtype=int)
    for i, j in combinations(range(vertices), 2):
        adjacency[i, j] = adjacency[j, i] = adjacent(i, j)
    return adjacency


def automorphisms(adj):
    n = len(adj)
    identity = tuple(range(n))
    def extend(current, unused):
        k = len(current)
        if k == n:
            yield current
            return
        for v in unused:
            if all(adj[k,j] == adj[v,w] for j,w in enumerate(current)):
                yield from extend(current+(v,), unused-{v})
    all_perms = set(extend((), set(identity)))
    generated, generators = {identity}, []
    for p in sorted(all_perms):
        if p in generated:
            continue
        generators.append(p)
        pending = list(generated)
        while pending:
            u = pending.pop()
            for g in generators:
                w = tuple(g[v] for v in u)
                if w not in generated:
                    generated.add(w)
                    pending.append(w)
    assert len(generated) == len(all_perms) and len({p[0] for p in generated}) == n
    return generators


@lru_cache(None)
def basis(n, k):
    masks = [sum(1 << i for i in c) for c in combinations(range(n), k)]
    occ = ((np.array(masks)[:, None] >> np.arange(n)) & 1).astype(float)
    return masks, {s:j for j,s in enumerate(masks)}, occ


def hopping(adj, k):
    masks, index, _ = basis(len(adj), k)
    row, col, signs = [], [], []
    for j, mask in enumerate(masks):
        for a in range(len(adj)):
            if not mask & (1<<a):
                continue
            for b in np.flatnonzero(adj[a]):
                b = int(b)
                if mask & (1<<b):
                    continue
                lo, hi = sorted((a,b))
                between = ((1<<hi)-1) ^ ((1<<(lo+1))-1)
                row.append(index[mask ^ (1<<a) ^ (1<<b)])
                col.append(j)
                signs.append(1 if (mask & between).bit_count()%2 else -1)
    return sparse.csr_matrix((signs,(row,col)), shape=(len(masks),len(masks)))


def sector(adj, n):
    v, nu, nd = len(adj), (n+1)//2, n//2
    up, dn = basis(v,nu)[2], basis(v,nd)[2]
    kinetic = sparse.kronsum(hopping(adj,nd), hopping(adj,nu), format="csr")
    doubles = (up @ dn.T).ravel()
    return kinetic, doubles


def low_band(ham, seed):
    dim = ham.shape[0]
    if dim <= 280:
        e, vec = eigh(ham.toarray())
    else:
        # A single Lanczos run can miss degenerate directions. Repeated solves
        # on the orthogonal complement test completeness independently.
        e, vec = eigsh(ham, k=min(8,dim-1), which="SA", tol=6e-12,
                       v0=seed.normal(size=dim))
    ground = e < e[0]+2e-8
    energy = e[0]
    vectors = vec[:, ground]
    if dim > 280:
        from scipy.sparse.linalg import LinearOperator
        while True:
            def apply(x):
                return ham @ x + 7 * (vectors @ (vectors.T @ x))
            shifted = LinearOperator(ham.shape, matvec=apply, dtype=float)
            ev, w = eigsh(shifted, k=2, which="SA", tol=8e-11, v0=seed.normal(size=dim))
            found = ev < energy+2e-8
            if not np.any(found):
                break
            vectors = np.linalg.qr(np.column_stack((vectors, w[:,found])))[0]
        gap = ev[0]-energy if ev[0] < energy+7-1e-7 else np.nan
    else:
        gap = e[~ground][0]-energy
    residual = np.linalg.norm(ham @ vectors - energy*vectors, axis=0).max()
    assert residual < 2e-7
    return energy, vectors, gap, residual


def raised(v, n, states):
    nu, nd = (n+1)//2, n//2
    um, _, _ = basis(v, nu)
    dm, _, _ = basis(v, nd)
    _, ui, _ = basis(v, nu+1)
    _, di, _ = basis(v, nd-1)
    out = np.zeros((len(ui)*len(di), states.shape[1]))
    # S+ = sum a†_up a_down in spin-major determinant order.
    for a in range(v):
        bit = 1<<a
        up = [(j,ui[m|bit], (-1)**((m & (bit-1)).bit_count()+nu))
              for j,m in enumerate(um) if not m&bit]
        dn = [(j,di[m^bit], (-1)**((m & (bit-1)).bit_count()))
              for j,m in enumerate(dm) if m&bit]
        if not up or not dn:
            continue
        u, newu, su = np.array(up).T
        d, newd, sd = np.array(dn).T
        src = u[:,None]*len(dm)+d
        dest = newu[:,None]*len(di)+newd
        out[dest] += (su[:,None]*sd)[:,:,None]*states[src]
    return out


def permuted_basis(v,k,p):
    masks, index, _ = basis(v,k)
    dest, signs = [], []
    for m in masks:
        image = [p[i] for i in range(v) if m&(1<<i)]
        dest.append(index[sum(1<<a for a in image)])
        signs.append((-1)**sum(a>b for a,b in combinations(image,2)))
    return np.array(dest), np.array(signs)


def is_irrep(states, generators, v, n):
    d = states.shape[1]
    if d==1:
        return True
    tests = []
    nu, nd = (n+1)//2, n//2
    for g in generators:
        u,su = permuted_basis(v,nu,g)
        t,st = permuted_basis(v,nd,g)
        indices = (u[:,None]*len(t)+t).ravel()
        signs = (su[:,None]*st).ravel()
        rep = states[indices].T @ (states*signs[:,None])
        assert np.linalg.norm(rep.T @ rep - np.eye(d)) < 2e-6
        tests.append(np.kron(np.eye(d),rep)-np.kron(rep.T,np.eye(d)))
    return np.count_nonzero(svdvals(np.vstack(tests)) < 1e-7) == 1


def charge_blocks(v,n,vectors,generators):
    m = (n%2)/2
    plus = raised(v,n,vectors)
    z, rotation = eigh(plus.T@plus + m*(m+1)*np.eye(vectors.shape[1]))
    spins = np.rint(np.sqrt(1+4*z)-1).astype(int)
    assert np.max(abs(z-spins*(spins+2)/4)) < 1e-6
    up, dn = basis(v,(n+1)//2)[2], basis(v,n//2)[2]
    blocks, details = [], []
    for spin2 in np.unique(spins):
        states = vectors @ rotation[:,spins==spin2]
        d = states.shape[1]
        charges = np.stack([states.T @ (states*(up[:,i,None]+dn[:,i]).reshape(-1,1))
                            for i in range(v)])
        centered = charges - np.eye(d)[None,:,:]*(n/v)
        assert np.max(abs(np.trace(centered,axis1=1,axis2=2))) < 3e-7
        # Row flattening keeps the Hilbert-Schmidt metric on real symmetric matrices.
        singular = svdvals(centered.reshape(v,-1))
        rank = int(np.count_nonzero(singular > 1e-8))
        blocks.append((centered, 2*(int(spin2)+1)))
        details.append((int(spin2),d,is_irrep(states,generators,v,n),rank,
                        min(singular[:rank], default=0.)))
    return blocks, details


def optimize_pure(blocks, seed, restarts):
    sizes = [a.shape[1]*r for a,r in blocks]
    ends = np.cumsum(sizes)[:-1]
    def evaluate(x, jac=False):
        norm = x @ x
        values = np.zeros(len(blocks[0][0]))
        deriv = []
        for xs,(charges,rank_cap) in zip(np.split(x,ends),blocks):
            a = xs.reshape(-1,rank_cap)
            ca = charges @ a
            values += (ca*a).sum(axis=(1,2))/norm
            if jac:
                deriv.append(ca.reshape(len(ca),-1))
        if jac:
            return (2/norm)*(np.hstack(deriv)-np.outer(values,x))
        return values
    best = np.inf
    for _ in range(restarts):
        x = seed.normal(size=sum(sizes))
        fit = least_squares(evaluate, x/np.linalg.norm(x), jac=lambda y:evaluate(y,True),
                            method="trf", tr_solver="lsmr", gtol=1e-12, max_nfev=200)
        best = min(best, fit.fun @ fit.fun)
    return best


def case(adj,name,n,u,kinetic,doubles,generators,restarts=16):
    seed = np.random.default_rng(73191+149*n+round(1000*u))
    energy, states, gap, residual = low_band(kinetic+sparse.diags(u*doubles),seed)
    blocks, details = charge_blocks(len(adj),n,states,generators)
    best = optimize_pure(blocks,seed,restarts)
    # If multiple spins coexist, even one uniform spin block suffices.
    allowed = any(d <= 2*(s+1) for s,d,_,_,_ in details)
    extreme = any((2*(s+1)+1)*(2*(s+1)+2)//2 > rank+1 for s,_,_,rank,_ in details)
    lower = 0.
    if len(details)==1:
        s,d,_,rank,sigma = details[0]
        if d>2*(s+1) and rank==d*(d+1)//2-1:
            lower = sigma**2*(1/(2*(s+1))-1/d)
    assert lower < best+2e-8 and (not allowed or best < 1e-8)
    return dict(graph=name,V=len(adj),N=n,U=u,energy=energy,multiplicity=states.shape[1],
                full_degeneracy=sum((s+1)*d for s,d,_,_,_ in details),
                spin2_D_irrep_charge_rank="|".join(f"{s}:{d}:{int(ir)}:{rank}"
                                                   for s,d,ir,rank,_ in details),
                next_gap=gap,eigen_residual=residual,random_starts=restarts,min_squared=best,
                svd_lower_numeric=lower,identity_witness=int(allowed),
                extreme_rank_witness=int(extreme))


GRAPHS = ["C5","C6","tri-prism","K4","K3,3","octahedron","cube","pent-prism",
          "Petersen","icosahedron","L(K6)"]


def plot_census(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    sectors = (3, 4, 5, 6)
    fig, ax = plt.subplots(figsize=(6.6, 4.9), layout="constrained")
    colors = ["#31627d", "#198374", "#a23f29"]
    markers = ["o", "s", "D"]
    for y, name in enumerate(GRAPHS):
        for n in sectors:
            pair = [r for r in rows if r["graph"] == name and int(r["N"]) == n]
            codes = [2 if float(r["svd_lower_numeric"]) > 0 else
                     (0 if int(r["identity_witness"]) else 1) for r in pair]
            assert {float(r["U"]) for r in pair} == {1, 4} and len(set(codes)) == 1
            code = codes[0]
            ax.scatter(n, y, marker=markers[code], color=colors[code], s=47, zorder=3)
    labels = ["Uniform pure state\nby spin multiplicity",
              "Uniform pure state\nwith deficient charge map", "Certified gap"]
    handles = [Line2D([], [], marker=m, linestyle="none", color=c, label=l, markersize=7)
               for m, c, l in zip(markers, colors, labels)]
    ax.legend(handles=handles, frameon=False, bbox_to_anchor=(1.01, 0.55),
              loc="center left", fontsize=9, labelspacing=1.2)
    ax.set(xticks=sectors, yticks=range(len(GRAPHS)), yticklabels=GRAPHS,
           xlabel="Electron number", xlim=(2.6, 6.4), ylim=(len(GRAPHS)-0.5, -0.5),
           title="Uniform density in the ground multiplet")
    ax.grid(axis="y", color="#e4e6e8", linewidth=0.6)
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.savefig(path.with_suffix(".pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--graphs",nargs="+",choices=GRAPHS,default=GRAPHS)
    p.add_argument("--N",nargs="+",type=int,default=[4,6,3,5])
    p.add_argument("--U",nargs="+",type=float,default=[1,4])
    p.add_argument("--out",type=Path,default=Path(__file__).with_suffix(".csv"))
    p.add_argument("--append",action="store_true")
    p.add_argument("--figure", action="store_true", help="Plot the completed 88-row table and exit")
    args=p.parse_args()
    if args.figure:
        plot_census(args.out)
        return
    previous=set()
    if args.append and args.out.exists():
        with args.out.open() as stream:
            previous={(r["graph"],int(r["N"]),float(r["U"])) for r in csv.DictReader(stream)}
    with args.out.open("a" if args.append else "w",newline="") as output:
        writer=None
        for name in args.graphs:
            adj=graph(name)
            generators=automorphisms(adj)
            for n in args.N:
                todo=[u for u in args.U if (name,n,u) not in previous]
                if not todo:
                    continue
                kinetic,doubles=sector(adj,n)
                for u in todo:
                    start=monotonic()
                    row=case(adj,name,n,u,kinetic,doubles,generators)
                    if writer is None:
                        writer=csv.DictWriter(output,fieldnames=row)
                        if output.tell()==0:
                            writer.writeheader()
                    writer.writerow(row)
                    output.flush()
                    print(name,n,u,row["spin2_D_irrep_charge_rank"],row["min_squared"],
                          f"{monotonic()-start:.2f}s",flush=True)


if __name__=="__main__":
    main()
