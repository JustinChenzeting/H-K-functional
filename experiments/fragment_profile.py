"""One-sided slopes and departure from affine charge interpolation at fixed shapes."""

import csv
import os

import numpy as np
from fragment_continuum import (
    feasible_energy,
    full_model,
    interval_family,
)
from fragment_dual import OUT, invert
from fragment_lattice import models


def main():
    continuum, masses = interval_family(11, 2)
    lattice, *_ = models((2, 2), (1.0, 1.0))
    cases = [
        ("soft continuum", continuum, masses),
        ("symmetric Hubbard", lattice, [np.array([0.5, 0.5])] * 2),
        (
            "asymmetric Hubbard",
            lattice,
            [np.array([0.69, 0.31]), np.array([0.27, 0.73])],
        ),
    ]
    mesh = np.unique(
        np.r_[
            np.linspace(0, 2, 81),
            1 + np.array([-1e-3, -1e-4, -1e-5, -1e-6, 1e-6, 1e-5, 1e-4, 1e-3]),
        ]
    )
    records = []
    for label, fam, shapes in cases:
        spatial = [
            b[1].h if label == "soft continuum" else b[1].h[::2, ::2] for b in fam.local
        ]
        v0 = np.concatenate(
            [-(t @ np.sqrt(s)) / np.sqrt(s) for t, s in zip(spatial, shapes)]
        )
        shifted = []
        kin = []
        for block, s, sl, t in zip(fam.local, shapes, fam.slices, spatial):
            k = np.sqrt(s) @ t @ np.sqrt(s)
            e1 = block[1].ground(v0[sl])[0]
            e2 = block[2].ground(v0[sl])[0]
            shifted.append(e2 - 2 * e1)
            kin.append(k)
        slopes = [kin[0] - kin[1] - shifted[1], kin[0] - kin[1] + shifted[0]]
        vals = []
        v = v0
        for q in mesh:
            target = np.r_[q * shapes[0], (2 - q) * shapes[1]]
            f, v, pi, res = invert(fam, target, v)
            assert res < 2e-7, (q, label, res)
            vals.append(f)
        vals = np.array(vals)
        i1 = mesh.searchsorted(1)
        chord = np.interp(mesh, [0, 1, 2], vals[[0, i1, -1]])
        deriv = np.diff(vals) / np.diff(mesh)
        assert min(np.diff(deriv)) > -8e-7 and np.max(vals - chord) < 2e-10
        gap = max(chord - vals)
        fd = [deriv[i1 - 1], deriv[i1]]
        assert max(abs(np.array(fd) - slopes)) < 2e-5
        if label == "symmetric Hubbard":
            assert gap < 2e-12
        else:
            assert gap > 1e-6
        if label == "soft continuum":
            # The two conditional profiles can relax between integers. Check an
            # interior ordinate by a separate full-space feasible wavefunction.
            target = np.r_[1.5 * shapes[0], 0.5 * shapes[1]]
            separated, addresses = full_model(fam, np.inf)
            lower, v, pi, _ = invert(separated, target, v0)
            upper, _ = feasible_energy(separated, addresses, target, v, pi)
            assert upper - lower < 2e-9
        print(
            label,
            "endpoints and center",
            vals[[0, i1, -1]],
            "slopes",
            slopes,
            "FD",
            fd,
            "jump",
            sum(shifted),
            "maximum chord excess",
            gap,
            flush=True,
        )
        records.extend(
            [[label, q, f, c, c - f, *slopes] for q, f, c in zip(mesh, vals, chord)]
        )
    with (OUT / "fragment_charge_profile.csv").open("w") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "model",
                "q",
                "Phi",
                "endpoint_chord",
                "chord_excess",
                "left_slope_at_1",
                "right_slope_at_1",
            ]
        )
        wr.writerows(records)
    figure(records)


def figure(records):
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.1), layout="constrained")
    for label, color in [
        ("soft continuum", "#155e75"),
        ("symmetric Hubbard", "#b3582e"),
        ("asymmetric Hubbard", "#776393"),
    ]:
        rows = [r for r in records if r[0] == label]
        q = np.array([r[1] for r in rows])
        f = np.array([r[2] for r in rows])
        gap = np.array([r[4] for r in rows])
        axes[0].plot(q, f - f[np.argmin(abs(q - 1))], label=label, color=color)
        if gap.max() > 1e-8:
            axes[1].plot(q, np.maximum(gap, 0), label=label, color=color)
    axes[0].set(ylabel="Fragment energy relative to q = 1")
    axes[1].set_ylabel("Integer-occupation chord minus fragment energy")
    axes[1].set_yscale("symlog", linthresh=1e-6)
    for ax in axes:
        ax.axvline(1, color="#444", ls=":", lw=0.8)
        ax.set(xlabel="Charge q on fragment A", xlim=(0, 2))
        ax.legend(fontsize=8)
    (OUT / "figs").mkdir(exist_ok=True)
    fig.savefig(OUT / "figs/fragment_charge_profile.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
