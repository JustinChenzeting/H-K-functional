"""A connected open-shell fragment with no saturated sites. Independent Fock-space check."""
from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix

from purity_gap import SITES, TOL, PAIRS, site_rows


def determinant_matrix(orbitals):
    """Coefficients of the normalized exterior product in the three-particle basis."""
    return np.linalg.det(orbitals[DETS])


DETS = np.array(list(combinations(range(2*SITES), 3)))
INDEX = {tuple(row): i for i, row in enumerate(DETS.tolist())}


def one_body_lift(h):
    rows, cols, values = [], [], []
    for col, det in enumerate(DETS.tolist()):
        for s, occ in enumerate(det):
            remaining = det[:s] + det[s+1:]
            for new in np.flatnonzero(abs(h[:, occ]) > 1e-15):
                if new in remaining:
                    continue
                t = sum(k < new for k in remaining)
                target = remaining[:t] + [new] + remaining[t:]
                rows.append(INDEX[tuple(target)])
                cols.append(col)
                values.append((-1)**(s+t) * h[new, occ])
    return coo_matrix((values, (rows, cols)), shape=(len(DETS),)*2).tocsr()


def main():
    v = np.sqrt(3)*site_rows(np.eye(3), normalize=False)
    core = np.zeros(SITES, complex)
    core[3:7] = [0.5, 0.5, -0.5, -0.5]
    assert np.linalg.norm(v.conj().T@core) < TOL
    h = np.eye(SITES) - v@v.conj().T - 2*np.outer(core, core.conj())
    assert np.max(abs(np.linalg.eigvalsh(h)-np.array([-1]+[0]*3+[1]*11))) < TOL
    from scipy.sparse.csgraph import connected_components
    assert connected_components(abs(h)>1e-12, directed=False)[0] == 1
    # Full spin-orbital lift, in site-major spin ordering.
    lift = one_body_lift(np.kron(h, np.eye(2)))
    c_up = np.kron(core, [1, 0])
    c_dn = np.kron(core, [0, 1])
    def shell_state(orb, spin):
        return determinant_matrix(np.column_stack([c_up, c_dn, np.kron(orb, spin)]))
    ground = np.stack([shell_state(v[:, i], spin) for i in range(3)
                       for spin in ([1, 0], [0, 1])], axis=1)
    residual = np.max(abs(lift@ground+2*ground))
    assert residual < TOL
    assert np.max(abs(ground.conj().T@ground-np.eye(6))) < TOL
    # One shared spin purifies the three spatial directions in the open shell.
    state = np.stack([ground[:,0] + ground[:,3], ground[:,4]], axis=1)/np.sqrt(3)
    target = 2*abs(core)**2 + 1/SITES
    def density(prob):
        return np.bincount((DETS//2).ravel(), weights=np.repeat(prob, 3), minlength=SITES)
    error = np.max(abs(density(np.sum(abs(state)**2, axis=1)) - target))
    assert error < TOL
    assert abs(np.vdot(state, lift@state).real+2) < TOL
    trial = shell_state(np.ones(SITES)/np.sqrt(SITES), [1, 0])
    assert np.max(abs(density(abs(trial)**2)-target)) < TOL
    upper = 2+np.vdot(trial, lift@trial).real

    # The diagonal map on traceless Hermitian matrices has squared smallest
    # singular value 1/25 in a Hilbert-Schmidt-orthonormal basis.
    generators = [np.diag([1,-1,0])/np.sqrt(2), np.diag([1,1,-2])/np.sqrt(6)]
    for i,j in PAIRS:
        for z in [1,1j]:
            m = np.zeros((3,3),complex)
            m[i,j], m[j,i] = z/np.sqrt(2), z.conjugate()/np.sqrt(2)
            generators.append(m)
    measurement = np.stack([np.diag(v@m@v.conj().T).real for m in generators], axis=1)
    assert np.max(abs(np.linalg.eigvalsh(measurement.T@measurement)
                      -np.array([1/25]*6+[2/25]*2))) < TOL
    assert abs(upper-(1-np.linalg.norm(v.conj().T@np.ones(SITES)/np.sqrt(SITES))**2)) < TOL
    print("connected sites, Fock dimension, first excitation gap", SITES, len(DETS), 1)
    print("max ground residual, purified density error", residual, error)
    print("ensemble and spin-purified Bp = -2; pure gap in [1/5400, upper]", upper)
    print("site density range", target.min(), target.max())


if __name__ == '__main__':
    main()
