"""Bosonic lattice Coulomb ground states at fixed areal density 1/4."""
import csv
from itertools import combinations, product
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh


def geometry(nx, ny):
    xy = np.indices((nx, ny)).reshape(2, -1).T
    shape = np.array([nx, ny])

    def sites(points):
        wrapped = points % shape
        return wrapped[:, 0] * ny + wrapped[:, 1]

    # The positive ground state is invariant under translations and reflections.
    # Use the square's axis swap as well when it is an isometry of the box.
    maps = []
    for swap in range(2 if nx == ny else 1):
        coords = xy[:, ::-1] if swap else xy
        for signs in product((-1, 1), repeat=2):
            for delta in xy:
                maps.append(sites(coords * signs + delta))
    hops = [sites(xy + d) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    diff = abs(xy[:, None] - xy)
    r2 = np.sum(np.minimum(diff, shape-diff)**2, axis=2)
    return maps, hops, r2


def projected_model(n, nx, ny):
    maps, hops, r2 = geometry(nx, ny)
    configs = np.asarray(list(combinations(range(nx*ny), n)), dtype=np.int16)
    bits = np.left_shift(np.int64(1), np.arange(nx*ny))
    masks = bits[configs].sum(axis=1)
    order = np.argsort(masks)
    configs, masks = configs[order], masks[order]
    canonical = masks.copy()
    for perm in maps:
        np.minimum(canonical, bits[perm][configs].sum(axis=1), out=canonical)
    reps, orbit, sizes = np.unique(canonical, return_inverse=True, return_counts=True)
    positions = configs[np.searchsorted(masks, reps)]
    labels = np.arange(len(reps))

    src, dst, values = [], [], []
    for site in positions.T:
        for hop in hops:
            new = hop[site]
            allowed = (reps & bits[new]) == 0
            moved = reps[allowed] ^ bits[site[allowed]] ^ bits[new[allowed]]
            a = labels[allowed]
            b = orbit[np.searchsorted(masks, moved)]
            src.extend(a)
            dst.extend(b)
            values.extend(-0.5*np.sqrt(sizes[a]/sizes[b]))
    kinetic = sparse.coo_matrix((values, (dst,src)), shape=(len(reps),len(reps))).tocsr()
    kinetic += sparse.eye(len(reps),format="csr") * (2*n)
    assert abs((kinetic-kinetic.T).data).max(initial=0) < 1e-13
    distances2 = r2[positions[:,:,None],positions[:,None,:]].astype(float)
    distances2[:,np.arange(n),np.arange(n)] = np.inf
    interaction = np.sum(1/np.sqrt(distances2),axis=(1,2))/2
    nearest = np.sort(distances2,axis=2)[:,:,:2]
    metrics = {
        "p_pair": (nearest[:,:,0] <= 1).mean(axis=1),
        "p_triple": (nearest[:,:,1] <= 1).mean(axis=1),
        "S1_per_particle": (1/nearest[:,:,0]).mean(axis=1),
        "S2_per_particle": (1/nearest[:,:,1]).mean(axis=1),
    }
    return kinetic, interaction, metrics, sizes, len(masks)


def solve(n, nx, ny):
    kinetic, interaction, metrics, sizes, full_dim = projected_model(n, nx, ny)
    rng = np.random.default_rng(4951+n)
    wmin = interaction.min()
    for coupling in (1,10,100,1000):
        matrix = kinetic + sparse.diags(coupling*(interaction-wmin))
        eigen, vecs = eigsh(matrix,k=2,sigma=-0.1,which="LM",v0=rng.normal(size=len(sizes)),
                            tol=1e-13)
        u = vecs[:,0]
        p = u**2
        residual = np.linalg.norm(matrix@u-eigen[0]*u)
        gap = eigen[1]-eigen[0]
        row = dict(N=n, lambda_value=coupling, nx=nx, ny=ny, h=1, density=n/(nx*ny),
                   configurations=full_dim, orbits=len(sizes), E_B=eigen[0]+coupling*wmin,
                   **{name: p@observable for name,observable in metrics.items()},
                   orbit_sector_gap=gap, residual=residual)
        if not (abs(p.sum()-1) < 1e-12 and residual < 1e-9 and gap > 1000*residual
                and 0 <= row["p_triple"] <= row["p_pair"]+1e-13
                and 0 < row["S2_per_particle"] <= row["S1_per_particle"]+1e-13):
            raise ArithmeticError(row)
        yield row


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open("w",newline="") as out:
        writer = None
        for n in (3,4,5,6):
            for row in solve(n,n,4):
                if writer is None:
                    writer = csv.DictWriter(out,fieldnames=row)
                    writer.writeheader()
                writer.writerow(row)
                out.flush()
                print(n,row["lambda_value"],row["p_triple"],row["S2_per_particle"],
                      row["S1_per_particle"],flush=True)
