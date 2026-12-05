"""Check the leading inverse-separation coefficient on a degenerate optimal face."""

import csv
from fractions import Fraction as Q

import numpy as np
from fragment_continuum import (
    feasible_energy,
    full_model,
    initial_potential,
    interval_family,
)
from fragment_dual import OUT, invert


def main():
    centers = [0, 1, 3, 8]
    qs = [0.5] * 4
    matchings = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
    coeffs = [
        sum(Q(1, 2 * abs(centers[j] - centers[i])) for i, j in pairs)
        for pairs in matchings
    ]
    coeff = min(coeffs)
    print("degenerate-face coefficients", coeffs, "minimum", coeff)
    fam, masses = interval_family(9, 4)
    n = np.concatenate([q * m for q, m in zip(qs, masses)])
    phi, v, _, _ = invert(fam, n, initial_potential(fam, masses))
    rows = []
    for r in (8, 16, 32, 64, 128, 256, 512, 1024, 2048):
        full, addr = full_model(fam, None, centers=np.array(centers) * r)
        lower, v, law, res = invert(full, n, v)
        upper, pres = feasible_energy(full, addr, n, v, law)
        empirical = r * (lower - phi)
        rows.append(
            (r, lower, upper, phi, empirical, empirical - float(coeff), res, pres)
        )
        # Check selection of the matching with minimum first-order coefficient.
        for pat, weight in zip(fam.patterns, law):
            expected = 0.5 if tuple(np.flatnonzero(pat)) in matchings[1] else 0
            assert abs(weight - expected) < 1e-9
        assert abs(upper - lower) < 3e-9 and res < 1e-8
    assert abs(rows[-1][5]) < 2e-5
    print(
        "R",
        rows[0][0],
        rows[-1][0],
        "R*gap",
        rows[0][4],
        rows[-1][4],
        "residual",
        rows[-1][5],
    )
    with (OUT / "fragment_leading.csv").open("w") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "R",
                "full_lower",
                "full_upper",
                "Phi",
                "R_gap",
                "coefficient_error",
                "inverse_mass_resid",
                "feasible_mass_resid",
            ]
        )
        wr.writerows(rows)


if __name__ == "__main__":
    main()
