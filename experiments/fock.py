"""Real hopping and double occupation in the entire fixed-particle sector."""

from itertools import combinations

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import least_squares, minimize


def hopping(bra, source, dest):
    if not bra >> source & 1 or (source != dest and bra >> dest & 1):
        return None
    next_state = bra ^ (1 << source)
    parity = (bra & ((1 << source) - 1)).bit_count() + (
        next_state & ((1 << dest) - 1)
    ).bit_count()
    return next_state | (1 << dest), (-1) ** parity


class Sector:
    def __init__(self, sites, particles, ring=False):
        self.sites = sites
        self.basis = [
            sum(1 << k for k in occ)
            for occ in combinations(range(2 * sites), particles)
        ]
        self.index = {state: i for i, state in enumerate(self.basis)}
        self.edges = [(i, i + 1) for i in range(sites - 1)]
        if ring and sites > 2:
            self.edges.append((0, sites - 1))
        self.occ = np.array(
            [[(s >> (2 * i) & 3).bit_count() for i in range(sites)] for s in self.basis]
        )
        self.double = (self.occ == 2).sum(axis=1)
        self.T = np.zeros((len(self.basis), len(self.basis)))
        for i, j in self.edges:
            for spin in range(2):
                term = self.one_body(2 * i + spin, 2 * j + spin)
                self.T -= term + term.T

    def one_body(self, dest, src):
        op = np.zeros((len(self.basis),) * 2)
        for col, state in enumerate(self.basis):
            out = hopping(state, src, dest)
            if out is not None:
                new, sign = out
                op[self.index[new], col] = sign
        return op

    def interaction(self, u):
        return self.T + np.diag(u * self.double)


def ground(h, occ, v):
    energy, states = eigh(h + np.diag(occ @ v), subset_by_index=[0, 0], driver="evr")
    state = states[:, 0]
    return energy[0], (state**2) @ occ, state


def legendre(h, occ, target, start=None):
    def obj(w):
        v = np.r_[w, 0.0]
        e, n, _ = ground(h, occ, v)
        return v @ target - e, (target - n)[:-1]

    fit = minimize(
        obj,
        np.zeros(occ.shape[1] - 1) if start is None else start,
        method="BFGS",
        jac=True,
        options={"gtol": 2e-11, "maxiter": 120},
    )
    return -fit.fun, np.r_[fit.x, 0.0], np.linalg.norm(fit.jac, np.inf)


def constrained(h, occ, target, rng, *, columns=1, starts=3, ftol=4e-13):
    # Z is the complete complex Fock vector or a density-matrix factor Γ=ZZ*.
    dim = len(h)
    obs = np.column_stack((np.ones(dim), occ[:, :-1]))
    goal = np.r_[1.0, target[:-1]]
    shape = (2, dim, columns)

    def energy(vec):
        a = vec.reshape(shape)
        ha = h @ a
        return np.sum(a * ha), (2 * ha).ravel()

    def eq(vec):
        a = vec.reshape(shape)
        return (a * a).sum(axis=(0, 2)) @ obs - goal

    def jac(vec):
        return (
            2 * vec.reshape(shape)[None, :, :, :] * obs.T[:, None, :, None]
        ).reshape(len(goal), -1)

    best = (np.inf, np.inf)
    energies = []
    for _ in range(starts):
        a = rng.normal(size=shape)
        a /= np.linalg.norm(a)
        masses = (a * a).sum(axis=(0, 2))

        def tilted(w, masses=masses):
            logits = np.log(masses) + occ[:, :-1] @ w
            probs = np.exp(logits - logits.max())
            return probs / probs.sum()

        tilt = least_squares(
            lambda w: (tilted(w) @ occ - target)[:-1],
            np.zeros(len(target) - 1),
            gtol=1e-14,
            ftol=1e-14,
            xtol=1e-14,
        )
        a *= np.sqrt(tilted(tilt.x) / masses)[None, :, None]
        opt = minimize(
            energy,
            a.ravel(),
            jac=True,
            method="SLSQP",
            constraints=[{"type": "eq", "fun": eq, "jac": jac}],
            options={"ftol": ftol, "maxiter": 600},
        )
        residual = np.max(np.abs(eq(opt.x)))
        if residual < 1e-9:
            energies.append(opt.fun)
            best = min(best, (opt.fun, residual))
    if not energies:
        raise ArithmeticError("No feasible restart")
    return *best, energies
