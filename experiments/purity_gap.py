"""Exact constrained search on a complex-hopping, spin-independent finite lattice."""
from itertools import combinations
from pathlib import Path
import csv

import mpmath as mp
import numpy as np
from scipy.optimize import minimize
import sympy as sp


OUT = Path(__file__).resolve().parent
PAIRS = list(combinations(range(3), 2))
PHASES = np.exp(1j * np.pi / 4) * np.array([1, -1, 1j, -1j])
SITES = 15
TOL = 4e-13


def constraints():
    """Each row penalizes the difference between an auxiliary and its two parents."""
    a = np.zeros((12, SITES), complex)
    for pair, (i, j) in enumerate(PAIRS):
        for k, z in enumerate(PHASES):
            row = 4 * pair + k
            a[row, [i, j, row + 3]] = [-1 / np.sqrt(2), -z / np.sqrt(2), 1]
    return a


def site_rows(primary, normalize=True):
    rows = list(primary)
    for i, j in PAIRS:
        for z in PHASES:
            row = (primary[i] + z * primary[j]) / np.sqrt(2)
            rows.append(row / np.linalg.norm(row) if normalize else row)
    return np.array(rows) / np.sqrt(SITES)


def certify():
    s = sp.Rational(1, 8)
    f = 4 - 2 * (sp.sqrt(1 + sp.sqrt(s)) + sp.sqrt(1 - sp.sqrt(s)))
    gap = 6 * f / SITES
    # Welch's bound is (tr G)^2 / rank G <= tr G^2.
    assert (sp.Rational(9, 2) - 3) / 2 == 6 * s
    # f(s)=4-2 sqrt(2+2 sqrt(1-s)): composition of increasing concave
    # square roots is strictly concave on [0,1]. Hence f increases and is convex.
    assert sp.simplify((sp.sqrt(1 + sp.sqrt(s)) + sp.sqrt(1 - sp.sqrt(s)))**2
                       - 2 - 2 * sp.sqrt(1-s)) == 0
    for q in [sp.Rational(0), sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(1)]:
        print(f"fixed total N=3, fragment charges ({2+q},{1-q}), Bp =", (q*gap).evalf(25))
    return gap


def check_state(rows, a, expected):
    assert np.max(abs(np.sum(abs(rows)**2, axis=1) - 1/SITES)) < TOL
    energy = np.linalg.norm(a @ rows)**2
    assert abs(energy - expected) < TOL
    return energy


def direct_search(a, seed, exact):
    """Independent full-site minimization. Each complex row is an arbitrary spinor."""
    rng = np.random.default_rng(seed)
    h = a.conj().T @ a
    def evaluate(x):
        raw = x.view(np.complex128).reshape(SITES, 2)
        norm = np.linalg.norm(raw, axis=1, keepdims=True)
        state = raw / norm
        action = h @ state
        grad = 2 * (action - state * (state.conj()*action).sum(axis=1, keepdims=True).real)
        return np.vdot(state, action).real / SITES, (grad/norm/SITES).ravel().view(float)

    results = []
    for _ in range(16):
        opt = minimize(evaluate, rng.normal(size=4*SITES), jac=True, method='L-BFGS-B',
                       options={'ftol': 1e-15, 'gtol': 3e-10, 'maxiter': 3000,
                                'maxcor': 15})
        results.append(opt.fun)
    assert min(results) >= exact-1e-12 and min(results) < exact+1e-10
    return results


def main():
    gap = certify()
    a = constraints()
    trine = np.array([[1, 0], [-0.5, np.sqrt(3)/2], [-0.5, -np.sqrt(3)/2]])
    check_state(site_rows(trine), a, float(gap))
    mixed = site_rows(np.eye(3))
    check_state(mixed, a, 0)
    assert np.max(abs(mixed.conj().T @ mixed - np.eye(3)/3)) < TOL
    # Site, valence spin, spectator spin. Core pair has a unique occupied state.
    psi = np.zeros((SITES, 2, 2), complex)
    psi[:, 0, 0], psi[:, 1, 0], psi[:, 0, 1] = mixed.T
    check_state(psi.reshape(SITES, 4), a, 0)
    spectator = psi.reshape(-1, 2).conj().T @ psi.reshape(-1, 2)
    assert np.allclose(spectator, np.diag([2/3, 1/3]), rtol=0, atol=TOL)
    opt = direct_search(a, 771103, float(gap))
    with (OUT/'purity_gap.csv').open('w') as f:
        w = csv.writer(f)
        w.writerow(['restart', 'full_site_pure_energy', 'exact_pure', 'excess'])
        for i, energy in enumerate(opt):
            w.writerow([i, energy, float(gap), energy - float(gap)])
    mp.mp.dps = 80
    print("gap exact, 75 digits", gap, gap.evalf(75))
    h = -sum(p*mp.log(p, 2) for p in [mp.mpf(1)/3, mp.mpf(2)/3])
    print("minimal spectator entropy (bits; fixed singly occupied spectator)", mp.nstr(h, 30))
    print("16 full-site starts: best, worst, max excess", min(opt), max(opt), max(opt)-float(gap))


if __name__ == '__main__':
    main()
