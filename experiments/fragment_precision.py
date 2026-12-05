"""Independent high-precision primal and spectral-dual witnesses for asymmetric dimers."""

import csv

import mpmath as mp
from fragment_dual import OUT

mp.mp.dps = 75


def one(x):
    return -2 * mp.sqrt(x * (1 - x))


def two(u, s, d):
    return u * s - 2 * mp.sqrt(1 - s) * (mp.sqrt(s + d) + mp.sqrt(s - d))


def dimer(u, d):
    lo, hi = abs(d), mp.mpf(1)
    for _ in range(225):
        mid = (lo + hi) / 2
        if mp.diff(lambda s: two(u, s, d), mid) > 0:
            hi = mid
        else:
            lo = mid
    s = (hi + lo) / 2
    return two(u, s, d), -mp.diff(lambda z: two(u, s, z), d)


def levels(u, v):
    e1 = (v - mp.sqrt(v * v + 4)) / 2
    a = -mp.sqrt(2)
    e2 = mp.eigsy(
        mp.matrix([[u + 2 * v, 0, a], [0, u, a], [a, a, v]]), eigvals_only=True
    )[0]
    return e1, e2


def main():
    shape_a, shape_b = map(mp.mpf, (".69", ".27"))
    weights = [mp.mpf("1.5"), mp.mpf(".5")]
    n_a = weights[0] * shape_a
    n_b = weights[1] * shape_b

    def energy(x, s):
        return (one(x) + two(3, s, 2 * n_a - x - 1) + one(shape_b)) / 2

    x, s = mp.findroot(
        (
            lambda x, s: mp.diff(lambda y: energy(y, s), x),
            lambda x, s: mp.diff(lambda y: energy(x, y), s),
        ),
        (0.65, 0.65),
        tol=mp.mpf("1e-69"),
    )
    assert max(abs(mp.im(x)), abs(mp.im(s))) < mp.mpf("1e-65")
    x = mp.re(x)
    s = mp.re(s)
    d = 2 * n_a - x - 1
    assert 0 < x < 1 and abs(d) < s < 1
    split = energy(x, s)
    fields_split = (-mp.diff(one, x), -mp.diff(one, shape_b))
    e_a, v_a = dimer(3, 2 * shape_a - 1)
    e_b, v_b = dimer(4, 2 * shape_b - 1)
    paired = (3 * e_a + e_b) / 4

    def dual(fields, inter, choice):
        va, vb = fields
        a1, a2 = levels(3, va)
        b1, b2 = levels(4, vb)
        mid = a1 + b1 + inter
        c = mid - a2 if choice == "split" else (b2 - a2) / 2
        return min(a2 + 2 * c, mid + c, b2) - va * n_a - vb * n_b - weights[0] * c

    rows = list(csv.DictReader((OUT / "fragment_lattice.csv").open()))
    max_gap = max_ed = mp.mpf(0)
    for r in [mp.inf, *[mp.mpf(row["R"]) for row in rows if row["case"] == "G"]]:
        inter = 1 / r
        upper = min(split + inter / 2, paired)
        lower = max(
            dual(fields_split, inter, "split"), dual((v_a, v_b), inter, "paired")
        )
        max_gap = max(max_gap, abs(upper - lower))
        if r != mp.inf:
            ref = next(
                mp.mpf(row["full_ED_dual"])
                for row in rows
                if row["case"] == "G" and mp.mpf(row["R"]) == r
            )
            max_ed = max(max_ed, abs(ref - upper))
        print(
            "R",
            mp.nstr(r, 8),
            "feasible",
            mp.nstr(upper, 32),
            "dual gap",
            mp.nstr(upper - lower, 5),
        )
    assert max_gap < mp.mpf("1e-62") and max_ed < mp.mpf("2e-11")
    print(
        "max primal-dual",
        mp.nstr(max_gap, 9),
        "max ED energy error",
        mp.nstr(max_ed, 9),
    )


if __name__ == "__main__":
    main()
