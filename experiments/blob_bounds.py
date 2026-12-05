"""Certified support-based interaction bounds, including the director's mixed differences."""

import os
from fractions import Fraction as R
from itertools import product
from math import isqrt
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
SCALE = 10**36


def kernel(distance, soft=True):
    if not soft:
        return (1 / R(distance),) * 2
    square = 1 + R(distance) ** 2
    k = isqrt((SCALE * SCALE * square.denominator) // square.numerator)
    return R(k, SCALE), R(k + 1, SCALE)


def difference(bounds, signs):
    return (
        sum(lo if s == 1 else -hi for (lo, hi), s in zip(bounds, signs)),
        sum(hi if s == 1 else -lo for (lo, hi), s in zip(bounds, signs)),
    )


def display(interval):
    return "[" + ", ".join(f"{float(v):.12g}" for v in interval) + "]"


def n2():
    signs = [1, -1, -1, 1]
    pairs = list(product([0, 100], [10, 110]))
    radius = R(1)
    full = [
        (kernel(abs(a - b) + 2 * radius)[0], kernel(abs(a - b) - 2 * radius)[1])
        for a, b in pairs
    ]
    coulomb = 2 / R(12) - 1 / R(108) - 1 / R(88)
    coulomb_intervals = [
        (
            kernel(abs(a - b) + 2 * radius, False)[0],
            kernel(abs(a - b) - 2 * radius, False)[1],
        )
        for a, b in pairs
    ]
    assert difference(coulomb_intervals, signs)[0] == coulomb and coulomb > 0
    print("unit Coulomb mixed-difference lower", coulomb, float(coulomb))
    full_diff = difference(full, signs)
    print("full soft second difference", display(full_diff))
    assert full_diff[0] > 0
    for c in [1000, 10**4, 10**6, 10**8]:
        half = []
        for a, b in pairs:
            upper = (
                kernel(abs(c - a) - 2 * radius)[1] + kernel(abs(c - b) - 2 * radius)[1]
            ) / 2
            # The Coulomb support bound in T's ledger also dominates the soft trial.
            assert upper <= 1 / (R(min(abs(c - a), abs(c - b))) - 2 * radius)
            half.append((0, upper))
        print("half soft c", c, "second difference", display(difference(half, signs)))


def four():
    radius = R(1, 1000)
    D = 1000
    signs = []
    asymptotic = 0
    bounds = {False: [], True: []}
    for bits in product([0, 1], repeat=3):
        near = sorted(pair[i] for pair, i in zip([(0, 5), (1, 6), (2, 9)], bits))
        span = near[-1] - near[0]
        sign = (-1) ** sum(bits)
        signs.append(sign)
        asymptotic += sign * R(1, 2 * span)
        for soft, entries in bounds.items():
            lo = kernel(span + 2 * radius, soft)[0] / 2
            hi = (
                kernel(span - 2 * radius, soft)[1] + kernel(D - 9 - 2 * radius, soft)[1]
            ) / 2
            entries.append((lo, hi))
        print(
            "bits",
            "".join(map(str, bits)),
            "L",
            span,
            "Coulomb",
            display(bounds[False][-1]),
            "soft",
            display(bounds[True][-1]),
        )
    assert asymptotic == R(5, 48)
    for soft, intervals in bounds.items():
        signed = difference(intervals, signs)
        print("four half signed", "soft" if soft else "Coulomb", display(signed))
        assert signed[0] > 0
    print("point Coulomb mixed difference", asymptotic)
    # Unordered pair masses: one quarter on each triangle edge and one loop.
    # Tight support has invertible incidence matrix, hence this is an extreme
    # point of the block-mass polytope allowing two particles on one blob.
    import sympy as sp

    incidence = sp.Matrix([[1, 0, 1, 0], [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 2]])
    assert incidence * sp.ones(4, 1) / 4 == sp.ones(4, 1) / 2
    assert abs(incidence.det()) == 4
    print("loop/triangle vertex support determinant", incidence.det())
    # Two moving half-charge centers always form the outer near pair.
    # This is the director's second-difference construction, independently of
    # the eight-configuration third-difference construction above.
    matched = []
    trial = []
    for a, b in product([0, 1], [7, 10]):
        span = b - a
        lo = kernel(span + 2 * radius)[0] / 2
        hi = (kernel(span - 2 * radius)[1] + kernel(D - 3 - 2 * radius)[1]) / 2
        matched.append((lo, hi))
        trial.append(
            (
                0,
                (kernel(10**7 - a - 2 * radius)[1] + kernel(10**7 - b - 2 * radius)[1])
                / 2,
            )
        )
    signed = difference(matched, [1, -1, -1, 1])
    spectator = difference(trial, [1, -1, -1, 1])
    print(
        "moving matched half pair",
        display(signed),
        "half pair with unit spectator",
        display(spectator),
    )
    assert signed[1] < spectator[0]


def plot_data():
    r = R(1, 10)
    c = 10**5
    Rvals = np.geomspace(3, 100, 140)

    def quadrature(order):
        nodes, weights = np.polynomial.legendre.leggauss(order)
        mass = weights * np.exp(-2 / (1 - nodes**2))
        mass /= mass.sum()
        offset = float(r) * (nodes[:, None] - nodes[None, :])
        return np.array(
            [
                np.sum(mass[:, None] * mass[None, :] / np.sqrt(1 + (rv + offset) ** 2))
                / 4
                for rv in Rvals
            ]
        )

    hartree = quadrature(100)
    assert np.max(abs(hartree - quadrature(64))) < 1e-12
    half = []
    full = []
    for rv in Rvals:
        sep = R(str(rv))
        half.append(float((kernel(c - 2 * r)[1] + kernel(c - sep - 2 * r)[1]) / 2))
        full.append(tuple(map(float, (kernel(sep + 2 * r)[0], kernel(sep - 2 * r)[1]))))
    full = np.array(full)
    return Rvals, half, full, hartree


def plot():
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    Rvals, half, full, hartree = plot_data()
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 3.8), layout="constrained")
    ax.fill_between(Rvals, 0, half, color="#358395", label="Allowed exact energy")
    ax.plot(Rvals, half, color="#155b68")
    ax.set(
        xlabel="Half-blob separation R",
        ylabel="F − T$_W$",
        ylim=(0, 1.3e-5),
        title="Half charges and a distant unit charge",
    )
    ax.legend()
    ax.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))
    bx.fill_between(
        Rvals,
        full[:, 0],
        full[:, 1],
        color="#99c8ca",
        label="Two unit charges, exact bounds",
    )
    bx.plot(Rvals, hartree, color="#9c4a32", label="Half charges, Hartree cross term")
    bx.plot(Rvals, 1 / (4 * Rvals), "k:", label="1/(4R)")
    bx.set(
        xlabel="Blob separation R",
        ylabel="Interaction energy",
        yscale="log",
        xscale="log",
    )
    bx.legend(fontsize=8)
    (OUT / "figs").mkdir(exist_ok=True)
    fig.savefig(OUT / "figs/no_go_blobs.png", dpi=180)
    print(
        "R endpoints, Hartree and half upper",
        [(Rvals[i], hartree[i], half[i]) for i in [0, -1]],
    )


if __name__ == "__main__":
    n2()
    four()
    plot()
