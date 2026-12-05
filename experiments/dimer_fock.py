"""Unrestricted pure and mixed searches with independent lower bounds."""

import csv
from pathlib import Path

import numpy as np
from fock import Sector, legendre
from scipy.optimize import minimize

OUT = Path(__file__).resolve().parent


def full_search(h, model, d, rng, columns, starts, triplet):
    # Split only by charge, never by total spin. Each block has arbitrary complex
    # amplitudes, including all triplets; ZZ* covers every ensemble at full rank.
    imbalance = model.occ[:, 0] - 1
    fav = 1 if d >= 0 else -1
    groups = [
        np.where(imbalance == fav)[0],
        np.where(imbalance == 0)[0],
        np.where(imbalance == -fav)[0],
    ]
    a = abs(d)
    k = np.sqrt((1 - a) / 2)
    order = np.concatenate(groups)
    internal = h[np.ix_(order, order)]
    cuts = np.cumsum([len(g) for g in groups])[:-1]
    dim = len(model.basis)

    def states(params):
        angle = params[0]
        sn, cs = np.sin(angle), np.cos(angle)
        small = k * sn
        dot_small = k * cs
        heavy = np.hypot(np.sqrt(a), small) if a else small
        dot_heavy = small * dot_small / heavy if a else dot_small
        weights = [heavy, np.sqrt(1 - a) * cs, small]
        deriv = [dot_heavy, -np.sqrt(1 - a) * sn, dot_small]
        blocks = np.split(params[1:].reshape(2, dim, columns), cuts, axis=1)
        norms = [np.linalg.norm(b) for b in blocks]
        units = [b / n for b, n in zip(blocks, norms)]
        psi = np.concatenate([w * b for w, b in zip(weights, units)], axis=1)
        return psi, weights, deriv, units, norms

    def fun(params):
        psi, weights, deriv, units, norms = states(params)
        hp = internal @ psi
        parts = np.split(2 * hp, cuts, axis=1)
        radial = [np.sum(g * b) for g, b in zip(parts, units)]
        grads = [
            w * (g - r * b) / n
            for w, g, r, b, n in zip(weights, parts, radial, units, norms)
        ]
        return np.sum(psi * hp), np.r_[
            np.dot(deriv, radial), np.concatenate(grads, axis=1).ravel()
        ]

    vals = []
    residuals = []
    triplet_weights = []
    for _ in range(starts):
        params = rng.normal(size=1 + 2 * dim * columns)
        params[0] = rng.uniform(0.2, 1.2)
        opt = minimize(
            fun,
            params,
            jac=True,
            method="BFGS",
            options={"gtol": 1e-11, "maxiter": 1200},
        )
        psi = states(opt.x)[0]
        mass = (psi**2).sum(axis=(0, 2))
        residuals.append(max(abs(mass.sum() - 1), abs(mass @ imbalance[order] - d)))
        vals.append(opt.fun)
        triplet_weights.append(np.sum(psi * (triplet[np.ix_(order, order)] @ psi)))
    return min(vals), max(residuals), vals, triplet_weights[np.argmin(vals)]


def main():
    grid = list(csv.DictReader((OUT / "dimer_grid.csv").open()))
    model = Sector(2, 2)
    rng = np.random.default_rng(543831)
    raising = sum(model.one_body(2 * i, 2 * i + 1) for i in range(2))
    sz = np.array(
        [
            sum(((s >> (2 * i)) & 1) - ((s >> (2 * i + 1)) & 1) for i in range(2)) / 2
            for s in model.basis
        ]
    )
    triplet = (raising @ raising.T + raising.T @ raising) / 4 + np.diag(sz**2) / 2
    assert np.allclose(triplet @ triplet, triplet) and np.trace(triplet) == 3
    records = []
    for r in grid:
        u, d = float(r["U"]), float(r["d"])
        h = model.interaction(u)
        n = np.array([1 + d, 1 - d])
        exact = float(r["F"])
        dual, _, _ = legendre(h, model.occ, n)
        for cols, starts in [(1, 3), (6, 3)]:
            f, res, vals, tr = full_search(
                h, model, d, rng, columns=cols, starts=starts, triplet=triplet
            )
            records.append(
                (
                    u,
                    d,
                    cols,
                    f - exact,
                    res,
                    len(vals),
                    max(vals) - exact,
                    dual - exact,
                    tr,
                )
            )
    with (OUT / "dimer_fock.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "U",
                "d",
                "columns",
                "best_error",
                "residual",
                "feasible_restarts",
                "worst_error",
                "dual_error",
                "triplet_weight",
            ]
        )
        writer.writerows(records)
    for cols in [1, 6]:
        sel = np.array([r for r in records if r[2] == cols])
        print(
            "cols",
            cols,
            "points",
            len(sel),
            "max best error, residual",
            *np.max(abs(sel[:, 3:5]), axis=0),
            "min feasible restarts",
            int(min(sel[:, 5])),
            "max worst error, dual error",
            *np.max(abs(sel[:, 6:8]), axis=0),
        )
        print(
            "max triplet population",
            max(sel[:, 8]),
            "points with a restart >1e-7 above F",
            sum(sel[:, 6] > 1e-7),
        )
        assert np.max(abs(sel[:, 3])) < 2e-8 and np.max(abs(sel[:, 7])) < 2e-9
        assert max(sel[:, 4]) < 1e-12 and max(sel[:, 8]) < 1e-6


if __name__ == "__main__":
    main()
