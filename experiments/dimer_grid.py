"""Independent constrained, Legendre, and exact real-root calculations, t=1."""

import csv
import os

import mpmath as mp
import numpy as np
import sympy as sp
from dimer_algebra import OUT, F, P, U, d, q, t, x
from scipy.optimize import brentq

mp.mp.dps = 85
DENSITIES = (
    "-0.999999",
    "-0.99",
    "-0.75",
    "-0.5",
    "-0.125",
    "-0.000001",
    "0",
    "0.000001",
    "0.125",
    "0.5",
    "0.75",
    "0.99",
    "0.999999",
)
REPULSIONS = ("0", "0.01", "0.1", "0.5", "1", "2", "5", "10", "50", "200")


def constrained(u, density):
    a = abs(density)
    lo, hi = a, mp.mpf(1)
    for _ in range(240):
        s = (lo + hi) / 2
        roots = (mp.sqrt(s + a), mp.sqrt(s - a))
        derivative = (
            u + sum(roots) / mp.sqrt(1 - s) - mp.sqrt(1 - s) * sum(1 / v for v in roots)
        )
        if derivative > 0:
            hi = s
        else:
            lo = s
    s = (lo + hi) / 2
    return u * s - 2 * mp.sqrt(1 - s) * (mp.sqrt(s + a) + mp.sqrt(s - a))


def ground(u, bias):
    h = mp.matrix(
        [
            [u + bias, 0, -mp.sqrt(2)],
            [0, u - bias, -mp.sqrt(2)],
            [-mp.sqrt(2), -mp.sqrt(2), 0],
        ]
    )
    eig, vec = mp.eigsy(h)
    return eig[0], vec[0, 0] ** 2 - vec[1, 0] ** 2


def legendre(u, target):
    def slope(bias):
        return ground(u, bias)[1] - target

    if target:
        width = float(u) + 4 / np.sqrt(1 - abs(float(target))) + 1
        initial = brentq(lambda b: float(slope(mp.mpf(b))), -width, width, xtol=1e-13)
        bias = mp.findroot(
            slope,
            (mp.mpf(initial), mp.mpf(initial) + mp.mpf("1e-7")),
            tol=mp.mpf("1e-75"),
        )
    else:
        bias = mp.mpf(0)
    eig, n = ground(u, bias)
    assert abs(n - target) < mp.mpf("1e-65")
    return eig - bias * target, bias


def mpq(r):
    return mp.mpf(int(r.p)) / int(r.q)


def intersections(u, a, p, intervals, phys, bias):
    expr = q.as_expr().subs({U: u, t: 1, d: a})
    low, high = intervals[0][0]
    nextlow = intervals[1][0][0]
    step = min(sp.Rational(1, 1000), (nextlow - high) / 10)
    probes = [
        (low - 1, [0, 0, 1]),
        (low - step, [0, 0, 1]),
        (high + step, [1]),
        (intervals[-1][0][1] + 1, [1, 2, 2]),
    ]
    for level, expected in probes:
        count = len(expected)
        cubic = sp.Poly(expr.subs(F, level), x)
        assert cubic.count_roots(-sp.oo, sp.oo) == count
        branches = []
        for (l, h), mult in cubic.intervals(eps=sp.Rational(1, 10**32)):
            bx = mpq((l + h) / 2)
            uv = mpq(u)
            line = mpq(level) + mpq(a) * bx
            ham = mp.matrix(
                [
                    [uv + bx, 0, -mp.sqrt(2)],
                    [0, uv - bx, -mp.sqrt(2)],
                    [-mp.sqrt(2), -mp.sqrt(2), 0],
                ]
            )
            eigen = mp.eigsy(ham, eigvals_only=True)
            distances = [abs(e - line) for e in eigen]
            branches.append(distances.index(min(distances)))
            assert mult == 1 and min(distances) < mp.mpf("1e-30")
        assert sorted(branches) == expected
    # Exact multiplicities at the algebraic root: disc(q)=0; b²-3ac > 0
    # rules out a triple zero since this cubic already has a repeated real zero.
    A, B, C, D = sp.Poly(expr, x).all_coeffs()
    triple_test = sp.Poly(B**2 - 3 * A * C, F)
    common = sp.gcd(p, triple_test)
    assert not common.count_roots(low, high)
    coeff = [
        mp.mpf(str(sp.N(c.subs(F, sp.Float(str(phys), 80)), 80))) for c in (A, B, C, D)
    ]
    aa, bb, cc, dd = coeff
    repeated = (9 * aa * dd - bb * cc) / (2 * (bb**2 - 3 * aa * cc))
    assert abs(repeated - bias) < mp.mpf("1e-48")
    return abs(repeated - bias)


def figures():
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 3.8), layout="constrained")
    from dimer_algebra import verify_identities, z

    quartic_expr = verify_identities()
    # Group by powers of U and preserve cancellations at z=1.
    terms = sp.Poly(quartic_expr, U).terms()
    stable = sum(sp.factor(c) * U**degree for (degree,), c in terms)
    quartic = sp.lambdify((U, z), stable, "numpy")

    def threshold(u):
        return np.sqrt(brentq(lambda v: quartic(u, v), 0, 1, xtol=1e-14))

    uvals = np.geomspace(0.009, 240, 220)
    critical = np.array([threshold(u) for u in uvals])
    left.fill_between(uvals, 0, critical, color="#8fc3ce")
    left.fill_between(uvals, critical, 1, color="#ece4d8")
    left.plot(uvals, critical, color="#124b5b")
    left.text(0.035, 0.60, "2 real roots")
    left.text(12, 0.22, "4 real roots")
    left.set(
        xscale="log",
        xlim=(uvals[0], uvals[-1]),
        xlabel="Repulsion U/t",
        ylabel="Density difference |d|",
        ylim=(0, 1),
    )
    for val, color in zip(
        ["0.1", "1", "10", "200"], ["#124b5b", "#aa5c32", "#6f7b3b", "#705997"]
    ):
        spec = P.subs({U: sp.Rational(val), t: 1})
        critical = threshold(float(val))
        # The identity of the next real root changes at the discriminant.
        for j, (lo, hi) in enumerate(
            [(0, critical - 1e-8), (critical + 1e-8, 1 - 1e-6)]
        ):
            densities = np.linspace(lo, hi, 65)
            gaps = []
            for den in densities:
                dr = sp.Rational(round(den * 10**10), 10**10)
                poly = sp.Poly(spec.subs(d, dr), F)
                intervals = poly.intervals(eps=sp.Rational(1, 10**12))
                roots = [(l + h) / 2 for (l, h), _ in intervals[:2]]
                gaps.append(float(roots[1] - roots[0]))
            right.plot(densities, gaps, color=color, label=val if j == 0 else None)
    right.set(
        yscale="log",
        xlabel="Density difference |d|",
        ylabel="Gap to next real root / t",
    )
    right.legend(title="U/t", fontsize=8)
    (OUT / "figs").mkdir(exist_ok=True)
    fig.savefig(OUT / "figs/dimer_roots.png", dpi=180)
    plt.close(fig)


def main():
    rows = []
    maxima = [mp.mpf(0)] * 4
    for us in REPULSIONS:
        for ds in DENSITIES:
            ur, dr = map(sp.Rational, (us, ds))
            u, a = map(mp.mpf, (us, ds))
            p = sp.Poly(P.subs({U: ur, t: 1, d: dr}), F)
            intervals = p.intervals(eps=sp.Rational(1, 10**70))
            roots = [mpq((l + h) / 2) for (l, h), m in intervals]
            f1 = constrained(u, a)
            f2, bias = legendre(u, a)
            gap = roots[1] - roots[0]
            errors = [abs(f1 - f2), abs(f1 - roots[0]), abs(f2 - roots[0])]
            if dr:
                tangent_error = intersections(ur, dr, p, intervals, roots[0], bias)
            else:
                tangent_error = mp.mpf(0)
                assert abs(f1 - (u - mp.sqrt(u * u + 16)) / 2) < mp.mpf("1e-62")
            if not ur:
                assert abs(f1 + 2 * mp.sqrt(1 - a * a)) < mp.mpf("1e-62")
            maxima = [max(v, e) for v, e in zip(maxima, errors + [tangent_error])]
            lower = u * abs(a) - 2 * mp.sqrt(1 - a * a)
            upper = u * abs(a) + (1 - abs(a)) * (u - mp.sqrt(u * u + 16)) / 2
            assert lower - mp.mpf("1e-62") <= f1 <= upper + mp.mpf("1e-62")
            assert roots[1] > upper
            rows.append(
                [
                    us,
                    ds,
                    mp.nstr(f1, 68),
                    len(roots),
                    mp.nstr(gap, 24),
                    *(mp.nstr(e, 6) for e in errors),
                ]
            )
    assert max(maxima[:3]) < mp.mpf("1e-62")
    with (OUT / "dimer_grid.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["U", "d", "F", "distinct_real", "gap", "CS-Leg", "CS-root", "Leg-root"]
        )
        writer.writerows(rows)
    print("rows", len(rows), "N1 nonzero density cases", sum(r[1] != "0" for r in rows))
    print(
        "max |CS-Leg| |CS-root| |Leg-root| |x_double-x_Leg|",
        *[mp.nstr(e, 10) for e in maxima],
    )
    print("minimum grid gap", min(rows, key=lambda r: mp.mpf(r[4]))[:5])
    for u in [mp.mpf(100), mp.mpf(10000), mp.mpf(10**6)]:
        a = mp.mpf("0.5")
        print(
            "U limit",
            float(u),
            "F-Ua+2sqrt(2a(1-a))",
            mp.nstr(constrained(u, a) - u * a + 2 * mp.sqrt(2 * a * (1 - a)), 12),
            "U*F(0)",
            mp.nstr(u * constrained(u, mp.mpf(0)), 12),
        )
    for eps in ["1e-4", "1e-8", "1e-12"]:
        print(
            "endpoint U=2, eps",
            eps,
            "(U-F)/sqrt(eps)",
            mp.nstr((2 - constrained(2, 1 - mp.mpf(eps))) / mp.sqrt(mp.mpf(eps)), 12),
        )
    figures()


if __name__ == "__main__":
    main()
