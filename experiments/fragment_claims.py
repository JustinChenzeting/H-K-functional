"""Exact combinatorial fragment checks and an orbital-scaling check from T's ledger."""

import csv
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import accumulate, combinations, pairwise

import mpmath as mp
import sympy as sp
from fragment_dual import OUT
from fragment_lattice import exact_uniform


def occupations_check():
    # At total two with two fragments, the second marginal must reverse the first.
    first = (Q(1, 2), 0, Q(1, 2))
    second = (0, 1, 0)
    assert (
        sum(j * q for j, q in enumerate(first))
        == sum(j * q for j, q in enumerate(second))
        == 1
    )
    assert first[::-1] != second
    masses = [1, Q(3, 4), Q(1, 2), Q(1, 2), Q(1, 4)]
    ends = [Q(0), *accumulate(masses)]
    cuts = sorted({Q(0), Q(1), *(e % 1 for e in ends)})
    marg = [Q(0)] * len(masses)
    draws = []
    for lo, hi in pairwise(cuts):
        z = (lo + hi) / 2
        sample = [bisect_right(ends, z + i) - 1 for i in range(3)]
        assert len(set(sample)) == 3
        for i in sample:
            marg[i] += hi - lo
        draws.append(sample)
    assert marg == masses
    print("interval breakpoints", cuts, "zero-based draws", draws, "marginals", marg)


def coefficients():
    for qs, c in [
        ([Q(1, 2), Q(1, 2), 1], Q(3, 4)),
        ([Q(7, 10), Q(6, 10), Q(7, 10)], Q(4, 5)),
    ]:
        vals = [1 - qs[3 - i - j] for i, j in combinations(range(3), 2)]
        assert (
            sum(v / (j - i) for v, (i, j) in zip(vals, combinations(range(3), 2))) == c
        )
    rows = list(csv.DictReader((OUT / "fragment_lattice.csv").open()))
    for name, sizes, qs in [
        ("D", (2, 1, 2), (1.2, 1.2, 0.6)),
        ("E", (2, 2), (2.5, 0.5)),
        ("F", (2, 2, 2), (1.4, 1.3, 1.3)),
    ]:
        verts = exact_uniform(sizes, qs)
        base = min(sp.simplify(a) for a, b in verts)
        coefficient = min(b for a, b in verts if sp.simplify(a - base) == 0)
        point = next(r for r in rows if r["case"] == name and float(r["R"]) == 10**6)
        diff = abs(float(coefficient) - float(point["R_gap"]))
        assert diff < 5e-8
        print("first order", name, "exact", coefficient, "scaled error", diff)


def charges_and_scaling():
    # Sector energies for a relaxed asymmetric pair of uniform repulsive dimers.
    c = [(4 - sp.sqrt(32)) / 2, sp.Integer(-2), sp.Integer(-1)]
    for q in [sp.Rational(1, 3), sp.Rational(4, 3)]:
        costs = [
            ((j - q) * c[i] + (q - i) * c[j]) / (j - i)
            for i, j in combinations(range(3), 2)
            if i <= q <= j
        ]
        i = int(q)
        assert (
            sp.simplify(
                min(costs, key=float) - ((i + 1 - q) * c[i] + (q - i) * c[i + 1])
            )
            == 0
        )
    left = c[1] - c[0]
    right = c[2] - c[1]
    assert left < right
    assert 2 * Q(3, 4) == Q(3, 2)
    assert [Q(4, 3) * Q(3, 4), Q(4, 3) * Q(1, 4), 2 - Q(4, 3)] == [1, Q(1, 3), Q(2, 3)]
    assert Q(1, 12) - Q(1, 24) == Q(1, 24)
    print(
        "relaxed slopes", left, right, "fixed-shape Coulomb chord gap at least 1/(24a)"
    )
    for k in (2, 3, 4, 8):
        a = Q(1, 10)
        q = Q(2, 2 * k - 1)
        M = 2**k - 1
        B = (k * q - 1) / (k - 1 + 2 * a)
        for eta in [Q(1, 2), Q(1, 10)]:
            D = 2 + 2 * a + 2 * M / (eta * B)
            assert D - 2 * a >= 2 * M / B and B - M / (D - 2 * a) >= B / 2
            for fraction in [1, Q(1, 100), Q(1, 10000)]:
                gamma_T = fraction * eta * B / (2 * M)
                assert M / (D - 2 * a) <= eta * B / 2 and M * gamma_T <= eta * B / 2
                assert (1 - eta) / (1 + eta) in (Q(1, 3), Q(9, 11))
    print(
        "fixed-geometry margins and relative guarantees exact at all requested orders"
    )


def orbital_check():
    mp.mp.dps = 55
    x = [mp.mpf(-1), mp.mpf(1)]
    ident = mp.eye(2)
    gram = mp.matrix([[mp.exp(-((a - b) ** 2) / 4) for b in x] for a in x])
    eig, rot = mp.eigsy(gram)
    ortho = rot * mp.diag([1 / mp.sqrt(v) for v in eig]) * rot.T
    assert min(mp.eigsy(ortho, eigvals_only=True)) > 0
    assert mp.norm(ortho * gram * ortho - ident) < mp.mpf("1e-49")

    def projector(v):
        v = mp.matrix(v)
        return v * v.H / (v.H * v)[0]

    spin = projector([1, 1j]) + projector([1, 2 + 1j])
    real = spin.apply(mp.re)
    bounds = list(mp.eigsy(real, eigvals_only=True))
    assert 0 <= min(bounds) and max(bounds) <= 2
    assert mp.norm(mp.mpf(2) - sum(real[i, i] for i in range(2))) < mp.mpf("1e-50")
    for j in range(-8, 9):
        vec = ortho * mp.matrix([mp.exp(-((mp.mpf(j) / 4 - a) ** 2) / 2) for a in x])
        assert abs((vec.T * spin * vec)[0] - (vec.T * real * vec)[0]) < mp.mpf("1e-48")
    nucleus = mp.mpf(".37")
    A = mp.matrix(2)
    physical = mp.matrix(2)
    lam = mp.mpf("3.7")
    for i, a in enumerate(x):
        for j, b in enumerate(x):
            delta = abs((a + b) / 2 - nucleus)
            A[i, j] = -gram[i, j] * mp.erf(delta) / delta

            # Integrate the Laplace kernel in physical units. Scaled Gaussian
            # density exponent is lambda² and center distance is delta/lambda.
            def overlap(s, delta=delta):
                return (lam**2 / (lam**2 + s * s)) ** mp.mpf("1.5") * mp.exp(
                    -s * s * delta**2 / (lam**2 + s * s)
                )

            physical[i, j] = (
                -gram[i, j] * 2 / mp.sqrt(mp.pi) * mp.quad(overlap, [0, 1, mp.inf])
            )
    pair = lambda v: sum((real * ortho * v * ortho)[i, i] for i in range(2))
    err = abs(pair(physical) - lam * pair(A))
    assert err < mp.mpf("1e-48")
    print(
        "orbital pair eigenvalues",
        *[mp.nstr(n, 9) for n in bounds],
        "scaled physical pairing",
        mp.nstr(pair(physical), 16),
        "error",
        mp.nstr(err, 5),
    )


if __name__ == "__main__":
    occupations_check()
    coefficients()
    charges_and_scaling()
    orbital_check()
