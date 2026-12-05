"""Pure-state obstruction for ordinary Hubbard hopping on the line graph of K6."""
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
import csv

import numpy as np
import sympy as sp
from scipy.linalg import helmert
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh

from purity_connected import DETS, determinant_matrix, one_body_lift


def main():
    edges = list(combinations(range(6), 2))
    n = len(edges)
    b = sp.Matrix([[int(i in e) for i in range(6)] for e in edges])
    adj = b*b.T-2*sp.eye(n)
    assert adj.eigenvals() == {8:1, 2:5, -2:9}
    proj = b*(sp.eye(6)-sp.ones(6)/6)*b.T/4
    assert proj*proj == proj and adj*proj == 2*proj
    gram = proj.multiply_elementwise(proj)
    assert gram.eigenvals() == {sp.Rational(1,3):1, sp.Rational(1,24):5, sp.Rational(1,8):9}
    # Real rank <= 4 for two complex spin amplitudes. All constants are rational.
    spatial_distance = Q(1,4)-Q(1,5)
    density_distance = spatial_distance/24
    loss = density_distance/(2*3)**2
    pure_margin = 4*loss
    repulsion = Q(1,1152)
    assert pure_margin == Q(1,4320)
    assert pure_margin - 2*repulsion/15 == Q(1,8640)

    h = -np.asarray(adj, float)
    lift = one_body_lift(np.kron(h, np.eye(2)))
    double = np.any(np.diff(DETS//2,axis=1) == 0,axis=1)
    v = np.array(b,float)@helmert(6).T/2
    core = np.ones(n)/np.sqrt(n)
    cup, cdn = np.kron(core,[1,0]), np.kron(core,[0,1])
    def det(orb, spin):
        return determinant_matrix(np.column_stack((cup,cdn,np.kron(orb,spin))))
    # Five real open-shell directions fit in three complex spin/ancilla columns.
    psi = np.column_stack([det(v[:,0]+1j*v[:,1],[1,0])+det(v[:,2]+1j*v[:,3],[0,1]),
                           det(v[:,4],[1,0])])/np.sqrt(5)
    mass = np.sum(abs(psi)**2,axis=1)
    site = np.bincount((DETS//2).ravel(),weights=np.repeat(mass,3),minlength=n)
    assert max(abs(site-1/5)) < 4e-13
    assert abs(mass[double].sum()-2/15) < 4e-13
    assert np.max(abs(lift@psi+18*psi)) < 4e-13
    assert np.max(abs(psi.conj().T@psi-np.diag([4/5,1/5]))) < 4e-13
    # The graph action is site-transitive, so averaging *any* interacting ground
    # state over graph automorphisms is a feasible ensemble at uniform density.
    # Uniform finite-grid pure trial: 3 distinct Fourier spin orbitals.
    orbital = np.exp(2j*np.pi*np.arange(n)/n)/np.sqrt(n)
    trial = det(orbital, [1,0])
    assert max(abs(np.bincount((DETS//2).ravel(),weights=np.repeat(abs(trial)**2,3),
                               minlength=n)-1/5)) < 4e-13
    rng = np.random.default_rng(131719)
    records = []
    for u in (Q(0), repulsion):
        hubbard = lift + diags(float(u)*double)
        e, vec = eigsh(hubbard, k=1, which='SA', tol=2e-13,
                       v0=rng.normal(size=len(DETS)), maxiter=1200)
        residual = np.linalg.norm(hubbard@vec[:,0]-e[0]*vec[:,0])
        assert residual < 2e-11
        assert -18-2e-11 <= e[0] <= -18+float(2*u/15)+2e-11
        trial_upper = np.vdot(trial,hubbard@trial).real
        records.append([str(u), e[0], residual, str(pure_margin-2*u/15), trial_upper])
    with (Path(__file__).with_name('purity_hubbard.csv')).open('w') as f:
        writer = csv.writer(f)
        writer.writerow(['U','uniform_ensemble_ED','ED_residual','exact_gap_lower','pure_trial_upper'])
        writer.writerows(records)
    print('T(6), uniform n=1/5, N=3: free ground energy -18, many-body gap 4')
    print('U, ensemble ED, residual, certified pure-ensemble gap, pure trial energy', records)


if __name__ == '__main__':
    main()
