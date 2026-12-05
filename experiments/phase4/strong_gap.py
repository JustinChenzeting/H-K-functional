"""Three particles at uniform density on a periodic 2D lattice; atomic units."""
import csv
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

SIDE = 6.0
COUPLINGS = (1, 2, 4, 8, 16, 32, 64, 100, 160, 250, 400, 630, 1000)


def geometry(m):
    """Relative positions of the first two particles, measured from the third."""
    sites = np.arange(m*m)
    xy = np.array(np.unravel_index(sites, (m, m))).T
    pairs = np.array(list(combinations(sites[1:], 2)))
    lookup = np.full((m*m, m*m), -1)
    i, j = pairs.T
    lookup[i,j] = lookup[j,i] = np.arange(len(pairs))
    displacements = np.stack((xy[i], xy[j], abs(xy[i]-xy[j])))
    dist = np.linalg.norm(np.minimum(displacements, m-displacements), axis=2)*SIDE/m
    shifts = np.array([np.ravel_multi_index(((xy+d) % m).T, (m,m))
                       for d in ((1,0), (-1,0), (0,1), (0,-1))])
    return i, j, lookup, shifts, (1/dist).sum(axis=0), (1/dist**2).sum(axis=0)


def kinetic(m, g, alternating, kx=0, ky=0):
    i, j, lookup, shifts, _, _ = g
    src = np.arange(len(i))
    rows, cols, values = [src], [src], [np.full(len(i), 6.0*(m/SIDE)**2)]
    angles = 2*np.pi*np.array([kx, -kx, ky, -ky])/m
    for step, new_site in enumerate(shifts):
        # Moving particle 3 by -step shifts both relative positions by step.
        for a,b,phase in ((new_site[i], j, 1), (i, new_site[j], 1),
                          (new_site[i], new_site[j], np.exp(-1j*angles[step]))):
            dest = lookup[a,b]
            ok = dest >= 0
            sign = np.where(a[ok] > b[ok], -1, 1) if alternating else 1
            rows.append(dest[ok])
            cols.append(src[ok])
            values.append(np.broadcast_to(-0.5*(m/SIDE)**2*phase*sign, (ok.sum(),)))
    matrix = sparse.coo_matrix((np.concatenate(values), (np.concatenate(rows), np.concatenate(cols))),
                               shape=(len(i),len(i))).tocsr()
    if np.max(np.abs(matrix.data.imag)) < 1e-12:
        matrix = matrix.real.tocsr()
    matrix.eliminate_zeros()
    assert np.max(np.abs((matrix-matrix.getH()).data), initial=0) < 2e-13
    return matrix


def lowest(matrix, rng):
    # Shifted Coulomb potential is nonnegative and the hard-core Dirichlet
    # kinetic form is nonnegative. Shift-invert orders the bottom from below.
    v0 = rng.normal(size=matrix.shape[0])
    if np.iscomplexobj(matrix.data):
        v0 = v0 + 1j*rng.normal(size=matrix.shape[0])
    e, v = eigsh(matrix, k=1, sigma=-0.01, which="LM", v0=v0, tol=3e-13)
    u = v[:,0]
    return e[0], u, np.linalg.norm(matrix@u-e[0]*u)


def scan(m):
    g = geometry(m)
    interaction, moment = g[-2:]
    wmin = interaction.min()
    boson = kinetic(m, g, False)
    # D4 acts on total momentum. All M_s=1/2 states (S=1/2 and S=3/2)
    # occur in the basis alternating only the first two coordinate labels.
    fblocks = [(kx,ky,kinetic(m,g,True,kx,ky))
               for kx in range(m//2+1) for ky in range(kx+1)]
    rng = np.random.default_rng(61596)
    for coupling in COUPLINGS:
        shift = sparse.diags(coupling*(interaction-wmin), format="csr")
        eb, b, rb = lowest(boson+shift, rng)
        fermion = []
        for kx, ky, block in fblocks:
            ef, _, rf = lowest(block+shift, rng)
            fermion.append((ef, kx, ky, rf))
        ef, kx, ky, _ = min(fermion)
        residual = max(rb, max(r[3] for r in fermion))
        prob = abs(b)**2
        hmoment = prob @ moment
        # Constant diagonal along translations of every relative configuration.
        target = np.zeros((m,m))
        masses = np.bincount(g[0], weights=prob, minlength=m*m)
        masses += np.bincount(g[1], weights=prob, minlength=m*m)
        masses[0] += prob.sum()
        for x,y in np.ndindex(m,m):
            target += np.roll(masses.reshape(m,m), (x,y), axis=(0,1))/(m*m)
        margin = np.max(abs(target-3/m**2))
        if residual > 1e-8 or ef < eb-1e-9 or margin > 1e-11:
            raise ArithmeticError((m,coupling,residual,ef-eb,margin))
        yield dict(mesh=m,h=SIDE/m,coupling=coupling,F_B=eb+coupling*wmin,
                   F_F=ef+coupling*wmin,gap=ef-eb,H_B=hmoment,C3_H_B=2*hmoment/3,
                   f_kx=kx,f_ky=ky,max_eigen_residual=residual,density_residual=margin)


def main():
    folder = Path(__file__).resolve().parent
    with (folder/"strong_gap.csv").open("w",newline="") as out:
        writer = None
        for m in (6,8):
            for row in scan(m):
                if writer is None:
                    writer = csv.DictWriter(out, fieldnames=row)
                    writer.writeheader()
                writer.writerow(row)
                out.flush()
                print(m,row["coupling"],row["gap"],row["C3_H_B"],flush=True)


if __name__ == "__main__":
    main()
