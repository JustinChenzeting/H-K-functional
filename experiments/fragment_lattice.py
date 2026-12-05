"""Fragment Legendre and primal LP compared to the full fixed-N Fock Hamiltonian."""

import csv
from itertools import combinations

import numpy as np
import sympy as sp
from fock import Sector, constrained
from fragment_dual import LP_OPTIONS, OUT, Block, Family, invert, occupations
from scipy.linalg import eigh
from scipy.optimize import linprog


def models(sizes, charges):
    n = sum(sizes)
    count = round(sum(charges))
    group = np.repeat(np.arange(len(sizes)), sizes)
    us = [3 + k for k in range(len(sizes))]
    pats = occupations(2 * np.array(sizes), count)
    local = []
    for k, size in enumerate(sizes):
        sectors = {}
        for m in sorted(set(pats[:, k])):
            s = Sector(size, int(m))
            sectors[m] = Block(s.interaction(us[k]), s.occ)
        local.append(sectors)
    system = Sector(n, count)
    full = np.diag((system.occ == 2) @ np.repeat(us, sizes)).astype(float)
    for i in range(n - 1):
        if group[i] == group[i + 1]:
            for spin in [0, 1]:
                op = system.one_body(2 * i + spin, 2 * i + 2 + spin)
                full -= op + op.T
    charges_basis = np.column_stack(
        [system.occ[:, group == k].sum(axis=1) for k in range(len(sizes))]
    )
    masks = [np.flatnonzero(np.all(charges_basis == m, axis=1)) for m in pats]
    cross = np.array(
        [
            sum(
                row[k] * row[j] / (j - k) for k, j in combinations(range(len(sizes)), 2)
            )
            for row in charges_basis
        ]
    )
    return Family(pats, sizes, local=local), system, full, masks, cross


def primal_lp(family, target):
    # Master variables: joint occupation law and conditional fragment states.
    # Start with Fock states and add local pure-state columns by reduced cost.
    pats = family.patterns
    keys = [(k, j) for k, local in enumerate(family.local) for j in local]
    nr = 1 + len(keys) + len(target) - 1
    density_rows = np.arange(1 + len(keys), nr)
    rhs = np.r_[1, np.zeros(len(keys)), target[:-1]]
    cols = []
    cost = []
    for pat in pats:
        col = np.zeros(nr)
        col[0] = 1
        for k, m in enumerate(pat):
            col[1 + keys.index((k, m))] = -1
        cols.append(col)
        cost.append(0.0)

    def append(k, j, n, e):
        col = np.zeros(nr)
        col[1 + keys.index((k, j))] = 1
        fulln = np.zeros(len(target))
        fulln[family.slices[k]] = n
        col[density_rows] = fulln[:-1]
        cols.append(col)
        cost.append(e)

    for k, j in keys:
        b = family.local[k][j]
        for i, n in enumerate(b.occ):
            append(k, j, n, b.h[i, i])
        e, n, _ = b.ground(np.zeros(family.sizes[k]))
        append(k, j, n, e)
    for iteration in range(100):
        lp = linprog(
            cost,
            A_eq=np.array(cols).T,
            b_eq=rhs,
            bounds=(0, None),
            method="highs",
            options=LP_OPTIONS,
        )
        if not lp.success:
            raise RuntimeError(lp.message)
        multipliers = lp.eqlin.marginals
        potential = -np.r_[multipliers[density_rows], 0.0]
        correction = np.zeros(len(family.sizes))
        added = False
        for i, (k, j) in enumerate(keys):
            v = potential[family.slices[k]]
            ev, n, _ = family.local[k][j].ground(v)
            reduced = ev - multipliers[1 + i]
            correction[k] = min(correction[k], reduced)
            if reduced < -1.5e-10:
                append(k, j, n, ev - v @ n)
                added = True
        if not added:
            return (
                lp.fun,
                lp.fun + correction.sum(),
                iteration + 1,
                np.max(abs(lp.eqlin.residual)),
            )
    raise RuntimeError("Primal state-column generation did not converge")


def exact_uniform(sizes, charges):
    N = round(sum(charges))
    pats = occupations(2 * np.array(sizes), N)
    qs = sp.Matrix([1, *[sp.Rational(str(q)) for q in charges[:-1]]])
    M = sp.Matrix([[1] * len(pats), *pats[:, :-1].T.tolist()])
    costs = []
    for m in pats:
        e = 0
        for k, (size, j) in enumerate(zip(sizes, m)):
            u = sp.Integer(3 + k)
            levels = (
                [0, 0, u]
                if size == 1
                else [0, -1, (u - sp.sqrt(u * u + 16)) / 2, u - 1, 2 * u]
            )
            e += levels[j]
        costs.append(e)
    vertices = []
    for s in combinations(range(len(pats)), len(qs)):
        sub = M[:, list(s)]
        if sub.det() == 0:
            continue
        weights = sub.inv() * qs
        if min(weights) < 0:
            continue
        base = sum(w * costs[i] for w, i in zip(weights, s))
        cross = sum(
            w
            * sum(
                sp.Rational(int(pats[i, a] * pats[i, b]), b - a)
                for a, b in combinations(range(len(sizes)), 2)
            )
            for w, i in zip(weights, s)
        )
        vertices.append((base, cross))
    return vertices


def main():
    cases = [
        ("A", (2, 2), (1.5, 0.5), None),
        ("B", (2, 1, 2), (0.5, 0.5, 1), None),
        ("C", (2, 2, 1), (0.7, 0.6, 0.7), None),
        ("D", (2, 1, 2), (1.2, 1.2, 0.6), None),
        ("E", (2, 2), (2.5, 0.5), None),
        ("F", (2, 2, 2), (1.4, 1.3, 1.3), None),
        ("G", (2, 2), (1.5, 0.5), (0.69, 0.27)),
    ]
    rows = []
    rng = np.random.default_rng(74291)
    for name, sizes, qs, shapes in cases:
        fam, sector, h0, masks, cross = models(sizes, qs)
        target = np.concatenate(
            [
                np.full(l, q / l)
                if shapes is None
                else np.array([shapes[k], 1 - shapes[k]]) * q
                for k, (l, q) in enumerate(zip(sizes, qs))
            ]
        )
        phi, _, _, _ = invert(fam, target)
        primal, plow, it, pres = primal_lp(fam, target)
        assert abs(phi - primal) < 8e-9 and plow - 1e-9 <= phi
        vertices = exact_uniform(sizes, qs) if shapes is None else []
        prev = np.inf
        for r in [0.25, 0.75, 2.0, 8.0, 32.0, 128.0, 1024.0, 10**6]:
            full = h0 + np.diag(cross / r)
            blocks = [Block(full[np.ix_(idx, idx)], sector.occ[idx]) for idx in masks]
            family = Family(fam.patterns, sizes, whole=blocks)
            f, v, pi, err = invert(family, target)
            # Independent ED in the original basis without sector decomposition.
            eig = eigh(
                full + np.diag(sector.occ @ v),
                eigvals_only=True,
                subset_by_index=[0, 0],
                check_finite=False,
            )[0]
            full_dual = eig - v @ target
            pair_count = sum(qs) * (sum(qs) - 1) / 2
            assert abs(f - full_dual) < 8e-12 and err < 3e-7
            assert -1e-10 <= f - phi <= pair_count / r + 1e-10 and f <= prev + 1e-10
            prev = f
            exact_err = np.nan
            if vertices:
                rr = sp.Rational(str(r))
                costs = [sp.simplify(a + b / rr) for a, b in vertices]
                ref = min(costs)
                assert all(sp.simplify(value - ref).is_nonnegative for value in costs)
                exact_err = float(abs(ref.evalf(60) - sp.Float(full_dual, 60)))
                assert exact_err < 2e-11
            pure = np.nan
            pure_res = np.nan
            # Distinct occupation sectors are orthogonal for both H and every
            # density observable. Check the actual pure superposition in the
            # original signed Fock basis, including the largest N=4 sectors.
            psi = np.zeros(len(sector.basis))
            for idx, block, weight in zip(masks, blocks, pi):
                if weight > 0:
                    psi[idx] = np.sqrt(weight) * block.ground(v, vector=True)[2]
            witness_energy = psi @ full @ psi
            witness_res = np.max(abs((psi**2) @ sector.occ - target))
            assert abs(witness_energy - full_dual) < 1e-10 and witness_res < 1e-9
            if (len(sector.basis) <= 60 and r in [0.75, 32.0, 10**6]) or (
                len(sector.basis) <= 120 and r == 32.0
            ):
                pure, pure_res, _ = constrained(full, sector.occ, target, rng, starts=4)
                assert abs(pure - f) < 2e-8 and pure_res < 1e-9
            rows.append(
                [
                    name,
                    str(sizes),
                    str(qs),
                    str(target.tolist()),
                    r,
                    phi,
                    primal,
                    plow,
                    pres,
                    it,
                    f,
                    full_dual,
                    err,
                    exact_err,
                    f - phi,
                    pair_count / r,
                    r * (f - phi),
                    pure,
                    pure_res,
                    str(
                        [
                            (tuple(map(int, m)), round(float(p), 8))
                            for m, p in zip(fam.patterns, pi)
                            if p > 1e-7
                        ]
                    ),
                    witness_energy,
                    witness_res,
                ]
            )
        print(
            name,
            "Phi",
            phi,
            "primal-dual",
            primal - phi,
            "LP it",
            it,
            "R*gap",
            rows[-1][16],
            flush=True,
        )
    with (OUT / "fragment_lattice.csv").open("w") as file:
        w = csv.writer(file)
        w.writerow(
            [
                "case",
                "sizes",
                "charges",
                "site_density",
                "R",
                "fragment_dual",
                "primal_upper",
                "primal_lower",
                "primal_residual",
                "LP_iterations",
                "full_sector_dual",
                "full_ED_dual",
                "density_error",
                "radical_error",
                "gap",
                "bound",
                "R_gap",
                "pure",
                "pure_residual",
                "occupation_law",
                "coherent_pure_energy",
                "coherent_pure_mass_error",
            ]
        )
        w.writerows(rows)
    print(
        "max primal-dual",
        max(abs(r[6] - r[5]) for r in rows),
        "full ED error",
        max(abs(r[10] - r[11]) for r in rows),
        "radical error",
        np.nanmax([r[13] for r in rows]),
        "pure",
        np.nanmax([abs(r[17] - r[10]) for r in rows]),
    )


if __name__ == "__main__":
    main()
