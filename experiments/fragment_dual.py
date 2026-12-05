"""Finite occupation law and a potential inversion with the fragment offsets eliminated."""

from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog, minimize

OUT = Path(__file__).resolve().parent
LP_OPTIONS = {
    "primal_feasibility_tolerance": 1e-10,
    "dual_feasibility_tolerance": 1e-10,
}


def occupations(capacities, particles):
    return np.array(
        [
            m
            for m in product(*(range(min(c, particles) + 1) for c in capacities))
            if sum(m) == particles
        ],
        dtype=int,
    )


@lru_cache(maxsize=128)
def _vertices(pattern_key, charge_key):
    patterns = np.asarray(pattern_key)
    charges = np.asarray(charge_key)
    constraints = np.vstack((np.ones(len(patterns)), patterns[:, :-1].T))
    rhs = np.r_[1, charges[:-1]]
    vertices = []
    for support in combinations(range(len(patterns)), len(rhs)):
        mat = constraints[:, support]
        if abs(np.linalg.det(mat)) < 1e-10:
            continue
        weights = np.linalg.solve(mat, rhs)
        if min(weights) < -1e-11:
            continue
        full = np.zeros(len(patterns))
        full[list(support)] = np.maximum(0, weights)
        if not any(np.max(abs(full - old)) < 1e-11 for old in vertices):
            vertices.append(full)
    if not vertices:
        raise ValueError("Infeasible occupation law")
    return np.array(vertices), constraints, rhs


def laws(patterns, charges):
    return _vertices(tuple(map(tuple, patterns)), tuple(np.round(charges, 13)))


class Block:
    def __init__(self, h, occ):
        self.h = np.asarray(h, dtype=float)
        self.occ = np.asarray(occ, dtype=float)

    def ground(self, v, hessian=False, vector=False):
        mat = self.h + np.diag(self.occ @ v)
        if hessian:
            eig, states = eigh(mat, check_finite=False)
        else:
            eig, states = eigh(mat, subset_by_index=[0, 0], check_finite=False)
        psi = states[:, 0]
        dens = (psi**2) @ self.occ
        if vector:
            return eig[0], dens, psi
        response = None
        if hessian:
            excited = eig - eig[0] > 1e-10
            elements = (self.occ * psi[:, None]).T @ states[:, excited]
            response = -2 * (elements / (eig[excited] - eig[0])) @ elements.T
        return eig[0], dens, response


class Family:
    """Evaluate either one full-sector eigenproblem or a sum of independent fragments."""

    def __init__(self, patterns, sizes, *, whole=None, local=None):
        self.patterns = patterns
        self.sizes = sizes
        self.slices = [
            slice(a, b) for a, b in zip(np.cumsum([0, *sizes[:-1]]), np.cumsum(sizes))
        ]
        self.whole = whole
        self.local = local

    def evaluate(self, v, hessian=False):
        if self.whole is not None:
            results = [b.ground(v, hessian) for b in self.whole]
            es, ds, hs = zip(*results)
            return np.array(es), np.array(ds), np.array(hs) if hessian else None
        es = np.zeros(len(self.patterns))
        ds = np.zeros((len(es), len(v)))
        hs = np.zeros((len(es), len(v), len(v))) if hessian else None
        for k, sl in enumerate(self.slices):
            for m in set(self.patterns[:, k]):
                energy, density, response = self.local[k][m].ground(v[sl], hessian)
                idx = self.patterns[:, k] == m
                es[idx] += energy
                ds[idx, sl] = density
                if hessian:
                    hs[idx, sl, sl] = response
        return es, ds, hs


def invert(family, target, start=None):
    n = np.asarray(target)
    free = np.ones(len(n), bool)
    free[np.cumsum(family.sizes) - 1] = False
    charges = [sum(n[sl]) for sl in family.slices]
    vertices, eq, rhs = laws(family.patterns, charges)
    w = np.zeros(len(n))
    if start is not None:
        for sl in family.slices:
            w[sl] = start[sl] - start[sl][-1]

    def expand(p):
        temp = np.zeros(len(n))
        temp[free] = p
        return temp

    cache = {}

    def values(p):
        key = p.tobytes()
        if key not in cache:
            pot = expand(p)
            es, ns, _ = family.evaluate(pot)
            cache.clear()
            cache[key] = (vertices @ es - pot @ n, (vertices @ ns - n)[:, free])
        return cache[key]

    p = w[free]
    vals, grads = values(p)
    if np.any(free) and np.linalg.norm(grads[np.argmin(vals)], np.inf) > 1e-12:

        def constr(y):
            return values(y[:-1])[0] - y[-1]

        def jac(y):
            return np.column_stack([values(y[:-1])[1], -np.ones(len(vertices))])

        result = minimize(
            lambda y: -y[-1],
            np.r_[p, vals.min()],
            jac=lambda y: np.r_[np.zeros(len(p)), -1],
            method="SLSQP",
            constraints=[{"type": "ineq", "fun": constr, "jac": jac}],
            options={"ftol": 2e-13, "maxiter": 400},
        )
        p = result.x[:-1]
    # A smooth active law has a negative-semidefinite density response. Polish
    # its stationarity only when the lower envelope also accepts the update.
    for _ in range(7):
        vals, grads = values(p)
        active = np.argmin(vals)
        g = grads[active]
        if not len(g) or max(abs(g)) < 2e-13:
            break
        _, _, hs = family.evaluate(expand(p), True)
        response = np.einsum("m,mij->ij", vertices[active], hs)[:, free][free, :]
        step = np.linalg.lstsq(response, -g, rcond=1e-12)[0]
        if np.max(abs(step)) > 2:
            step *= 2 / np.max(abs(step))
        trial = p + step
        newval, newgrad = values(trial)
        if newval.min() < vals.min() - 2e-12 or np.linalg.norm(
            newgrad[active]
        ) >= np.linalg.norm(g):
            break
        p = trial
    w = expand(p)
    energies, densities, _ = family.evaluate(w)
    lp = linprog(
        energies,
        A_eq=eq,
        b_eq=rhs,
        bounds=(0, None),
        method="highs",
        options=LP_OPTIONS,
    )
    if not lp.success:
        raise ValueError(lp.message)
    # Charge dual multipliers convert the inner LP into a supporting potential
    # for the original unpartitioned N-electron Legendre problem.
    shift = np.r_[-lp.eqlin.marginals[1:], 0.0]
    v = w + np.repeat(shift, family.sizes)
    all_levels = energies + family.patterns @ shift
    lower = all_levels.min() - v @ n
    pi = lp.x
    deg = np.flatnonzero(all_levels <= all_levels.min() + 2e-10)
    if np.max(abs(pi @ densities - n)) > 1e-9 and len(deg) > 1:
        m = len(deg)
        q = len(n)
        # Minimize worst density residual among mixtures on the exposed face.
        cm = np.column_stack((densities[deg].T, -np.ones(q)))
        cn = np.column_stack((-densities[deg].T, -np.ones(q)))
        match = linprog(
            np.r_[np.zeros(m), 1.0],
            A_eq=np.column_stack([eq[:, deg], np.zeros(len(rhs))]),
            b_eq=rhs,
            A_ub=np.vstack((cm, cn)),
            b_ub=np.r_[n, -n],
            bounds=(0, None),
            method="highs",
            options=LP_OPTIONS,
        )
        if match.success:
            pi = np.zeros_like(lp.x)
            pi[deg] = match.x[:-1]
    return lower, v, pi, np.max(abs(pi @ densities - n))
