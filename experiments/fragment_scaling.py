"""Alternating fragment differences at arbitrary scale; rigorous soft-Coulomb enclosures."""

import csv
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import ceil

import numpy as np
from blob_bounds import kernel
from fragment_continuum import feasible_energy, full_model, interval_blocks
from fragment_dual import LP_OPTIONS, OUT, Family, invert, occupations
from scipy.integrate import quad
from scipy.optimize import linprog


def geometry(k):
    radius = Q(1, 10)
    q = Q(2, 2 * k - 1)
    c = 2 - k * q
    B = (k * q - 1) / (k - 1 + 2 * radius)
    D = 2 + ceil(2 ** (k + 1) / B)
    for bits in product((0, 1), repeat=k):
        centers = [i + 1 if b else k + (i + 1) * D for i, b in enumerate(bits)] + [
            k + (k + 1) * D
        ]
        sign = (-1) ** (k - sum(bits))
        yield bits, centers, [q] * k + [c], radius, sign


def interaction_interval(centers, charges, a, soft=True):
    # Unordered pairs. A loop contributes two to its one-site marginal.
    edges = list(combinations_with_replacement(range(len(centers)), 2))
    mat = np.array(
        [[int(i == k) + int(j == k) for i, j in edges] for k in range(len(centers))]
    )
    low = []
    high = []
    for i, j in edges:
        sep = abs(centers[i] - centers[j])
        low.append(kernel(sep + 2 * a, soft)[0])
        high.append(kernel(max(0, sep - 2 * a), soft)[1] if soft or i != j else Q(0))

    def lp(cost, upper=False):
        bounds = [
            (0, 0) if upper and not soft and i == j else (0, None) for i, j in edges
        ]
        fit = linprog(
            np.array(cost, float),
            A_eq=mat,
            b_eq=np.array(charges, float),
            bounds=bounds,
            method="highs",
            options=LP_OPTIONS,
        )
        assert fit.success
        return fit

    # Floating LP discovers candidate certificates; validate them in fractions.
    approx = lp(low).eqlin.marginals
    y = [Q(round(v * 10**14), 10**14) for v in approx]
    excess = max([Q(0)] + [y[i] + y[j] - c for (i, j), c in zip(edges, low)])
    dual = sum(q * (v - excess / 2) for q, v in zip(charges, y))
    weights = [Q(x).limit_denominator(10**6) for x in lp(high, upper=True).x]
    assert all(w >= 0 for w in weights) and all(
        sum(int(n) * w for n, w in zip(row, weights)) == q
        for row, q in zip(mat, charges)
    )
    assert soft or all(w == 0 for (i, j), w in zip(edges, weights) if i == j)
    assert all(y[i] + y[j] - excess <= c for (i, j), c in zip(edges, low))
    upper = sum(w * c for w, c in zip(weights, high))
    return dual, upper


def bump_kinetic(radius):
    def b(y):
        return np.exp(-1 / (1 - y * y))

    norm = quad(lambda y: b(y) ** 2, -1, 1, epsabs=1e-13, epsrel=1e-13)[0]
    grad = quad(
        lambda y: (2 * y * b(y) / (1 - y * y) ** 2) ** 2,
        -1,
        1,
        epsabs=1e-13,
        epsrel=1e-13,
    )[0]
    return grad / (float(radius) ** 2 * norm)


def grid_test(k, scales):
    # x is the coordinate after undoing the dilation. In F/gamma the kinetic
    # coefficient is gamma. Subtracting the orbital-inversion potential before
    # diagonalization removes exactly the common gamma*T_W term.
    records = []
    nodes = 3
    a = 0.1
    h = 2 * a / (nodes + 1)
    x = -a + h * np.arange(1, nodes + 1)
    phi = np.exp(-1 / (1 - (x / a) ** 2))
    phi /= np.linalg.norm(phi)
    t = (
        np.diag(np.full(nodes, 1 / h**2))
        + np.diag(np.full(nodes - 1, -0.5 / h**2), 1)
        + np.diag(np.full(nodes - 1, -0.5 / h**2), -1)
    )
    shifted = t - np.diag((t @ phi) / phi)
    tw = 2 * (phi @ t @ phi)
    for gamma in scales:
        local = [
            interval_blocks(nodes, j, (x, gamma * shifted, phi**2))[0]
            for j in range(k + 1)
        ]
        fam = Family(occupations([2] * (k + 1), 2), [nodes] * (k + 1), local=local)
        lower = upper = sum_f = 0.0
        for _, centers, qs, _, sign in geometry(k):
            target = np.concatenate([float(q) * phi**2 for q in qs])
            full, addr = full_model(fam, 0, local_grid=x, centers=centers)
            val, v, law, _ = invert(full, target)
            up, _ = feasible_energy(full, addr, target, v, law)
            assert up >= val - 1e-7, (gamma, centers, val, up)
            # Numerical (not exact) outward allowance for the three-node test.
            scale = (
                1
                + max(np.linalg.norm(b.h, np.inf) for b in full.whole)
                + 2 * max(abs(v))
            )
            pad = 128 * np.finfo(float).eps * scale
            lower += (val if sign == 1 else -up) - pad
            upper += (up if sign == 1 else -val) + pad
            sum_f += gamma * tw + up + pad
        print(
            "grid",
            k,
            "gamma",
            gamma,
            "Delta/gamma",
            lower,
            upper,
            "relative lower",
            lower / sum_f,
            flush=True,
        )
        assert lower > 0
        records.append((gamma, lower, upper, lower / sum_f))
    return records


def sharp_relative():
    # All proper configurations can be diluted while the all-near case
    # retains a mandatory near pair. Give an exact BOUND for their ratio.
    for k in (2, 3, 5, 8):
        a = Q(1, 10)
        q = Q(2, 2 * k - 1)
        tw_upper = 128 / a**2
        soft_B = (k * q - 1) * kernel(k - 1 + 2 * a)[0]
        for digits in (1, 2, 3, 4):
            epsilon = Q(1, 10**digits)
            # S=total F in proper configurations; enforce S/F_high <= eps/2.
            D = 1 + ceil(4 * (2**k - 1) / (epsilon * soft_B))
            gamma = epsilon * soft_B / (4 * (2**k - 1) * tw_upper)
            ratio = (2**k - 1) * (gamma * tw_upper + 1 / (D - 2 * a)) / soft_B
            guaranteed = (1 - ratio) / (1 + ratio)
            assert guaranteed >= 1 - epsilon and 0 < gamma < 1
            print(
                "sharp",
                k,
                "target",
                float(1 - epsilon),
                "D",
                D,
                "gamma",
                float(gamma),
                "relative at least",
                float(guaranteed),
            )


def main():
    sharp_relative()
    rows = []
    certs = {}
    for k in (2, 3, 4, 5, 8):
        pos = neg = total = Q(0)
        for bits, centers, qs, a, sign in geometry(k):
            l, u = interaction_interval(centers, qs, a)
            pos += l if sign == 1 else -u
            neg += u if sign == 1 else -l
            total += u
        assert 0 < pos <= neg
        certs[k] = (pos, neg)
        # |b'|<=8/e², integral of b² >= e^(-8/3), hence T_W < 128/a².
        tw_upper = 128 / a**2
        for gamma in map(Q, ["1e-8", "1e-5", "1e-2", "1", "100", "1000000"]):
            sum_energy_upper = 2**k * gamma**2 * tw_upper + gamma * total
            relative = gamma * pos / sum_energy_upper
            rows.append(
                [
                    k,
                    str(gamma),
                    float(gamma * pos),
                    float(gamma * neg),
                    float(pos),
                    float(neg),
                    float(relative),
                    float(pos / total),
                ]
            )
        print(
            "k",
            k,
            "Delta/gamma",
            float(pos),
            float(neg),
            "dilute relative lower",
            float(pos / total),
            "gamma=1e-8 relative lower",
            rows[-6][-2],
            flush=True,
        )
    with (OUT / "fragment_scaling.csv").open("w") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "k",
                "gamma",
                "Delta_lower",
                "Delta_upper",
                "Delta_over_gamma_lower",
                "Delta_over_gamma_upper",
                "relative_error_lower",
                "dilute_lower_limit",
            ]
        )
        wr.writerows(rows)
    # The same one-dimensional center geometry embeds isometrically in R³.
    # For true Coulomb use distinct-blob trial pairs (same-blob upper costs
    # would be unbounded); the lower LP still permits all same-blob pairs.
    hard_rows = []
    for k in (2, 3, 4, 5, 8):
        lo = hi = total = Q(0)
        for bits, centers, qs, a, sign in geometry(k):
            lb, ub = interaction_interval(centers, qs, a, soft=False)
            lo += lb if sign == 1 else -ub
            hi += ub if sign == 1 else -lb
            total += ub
        assert 0 < lo <= hi
        hard_rows.append(
            [k, str(lo), str(hi), str(total), float(lo), float(hi), float(lo / total)]
        )
        print(
            "3D Coulomb",
            k,
            "Delta/gamma",
            float(lo),
            float(hi),
            "dilute relative lower",
            float(lo / total),
        )
    with (OUT / "fragment_scaling_coulomb.csv").open("w") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "k",
                "exact_lower",
                "exact_upper",
                "exact_sum_upper",
                "lower",
                "upper",
                "relative_limit_lower",
            ]
        )
        wr.writerows(hard_rows)
    print("base compact bump kinetic", bump_kinetic(Q(1, 10)))
    sample = grid_test(3, [1e-5, 0.001, 1.0, 1000.0])
    with (OUT / "fragment_scaling_grid.csv").open("w") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "gamma",
                "Delta_over_gamma_lower",
                "Delta_over_gamma_upper",
                "relative_error_lower",
            ]
        )
        wr.writerows(sample)
    for _, l, u, _ in sample:
        assert (
            float(certs[3][0]) - 1e-8 <= l <= u + 1e-8
            and u <= float(certs[3][1]) + 1e-8
        )


if __name__ == "__main__":
    main()
