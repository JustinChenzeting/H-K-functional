"""Exact interval arithmetic for T's higher-order relocated-blob construction."""

from fractions import Fraction as R
from itertools import pairwise, product
from math import ceil

from blob_bounds import kernel


def pairing(charges):
    # Place contiguous mass intervals for near sites first, the remote sites
    # next. Split at all endpoints on either semicircle and pair antipodes.
    cuts = [R(0)]
    for mass in charges:
        cuts.append(cuts[-1] + mass)
    assert cuts[-1] == 2
    ends = sorted({R(0), R(1)} | {value % 1 for value in cuts})
    weights = {}
    from bisect import bisect_right

    for lo, hi in pairwise(ends):
        mid = (lo + hi) / 2
        i = bisect_right(cuts, mid) - 1
        j = bisect_right(cuts, mid + 1) - 1
        weights[i, j] = weights.get((i, j), 0) + hi - lo
    assert all(i != j for i, j in weights)
    assert sum(weights.values()) == 1
    for i, value in enumerate(charges):
        assert sum(w for edge, w in weights.items() if i in edge) == value
    return weights


def main():
    a = R(1, 10)
    for k in (2, 3, 4, 5, 8, 12):
        q = R(2, 2 * k - 1)
        c = 2 - k * q
        assert (k - 1) * q <= 1 < k * q
        b = (k * q - 1) / (k - 1 + 2 * a)
        D = 2 + ceil(2 ** (k + 1) / b)
        soft_b = (k * q - 1) * kernel(k - 1 + 2 * a)[0]
        n = 0
        for bits in product((0, 1), repeat=k):
            if all(bits):
                continue
            centers = [j + 1 if bit else k + (j + 1) * D for j, bit in enumerate(bits)]
            centers.append(k + (k + 1) * D)
            sites = sorted(zip(centers, [q] * k + [c]))
            weights = pairing([mass for center, mass in sites])
            assert all(abs(sites[i][0] - sites[j][0]) >= D for i, j in weights)
            for soft in (False, True):
                upper = sum(
                    w * kernel(abs(sites[i][0] - sites[j][0]) - 2 * a, soft)[1]
                    for (i, j), w in weights.items()
                )
                assert upper <= 1 / (D - 2 * a)
            n += 1
        low = b - n / (D - 2 * a)
        low_soft = soft_b - n / (D - 2 * a)
        assert low > 0 and low_soft > 0
        print(
            "k",
            k,
            "configs",
            n + 1,
            "D",
            D,
            "Coulomb lower",
            low,
            float(low),
            "soft lower",
            float(low_soft),
        )


if __name__ == "__main__":
    main()
