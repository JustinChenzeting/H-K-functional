"""Soft-Coulomb two-electron inversion on disconnected intervals with prescribed density."""

import csv
import os

import numpy as np
from fragment_dual import OUT, Block, Family, invert, occupations
from scipy import sparse

RADIUS = 1.5


def grid(nodes, k):
    h = 2 * RADIUS / (nodes + 1)
    x = -RADIUS + h * np.arange(1, nodes + 1)
    t = (
        np.diag(np.full(nodes, 1 / h**2))
        + np.diag(np.full(nodes - 1, -0.5 / h**2), 1)
        + np.diag(np.full(nodes - 1, -0.5 / h**2), -1)
    )
    profile = np.cos(np.pi * x / (2 * RADIUS)) * np.exp(
        (0.32 - 0.18 * k) * np.sin(1.5 * x) + (0.18 - 0.15 * k) * np.cos(2.1 * x)
    )
    profile /= np.linalg.norm(profile)
    return x, t, profile**2


def interval_blocks(nodes, k, onebody=None):
    x, t, mass = grid(nodes, k) if onebody is None else onebody
    ii, jj = np.triu_indices(nodes)
    rows = []
    cols = []
    data = []
    for idx, (i, j) in enumerate(zip(ii, jj)):
        rows.append(i * nodes + j)
        cols.append(idx)
        data.append(1 if i == j else 2**-0.5)
        if i != j:
            rows.append(j * nodes + i)
            cols.append(idx)
            data.append(2**-0.5)
    sym = sparse.csr_matrix((data, (rows, cols)), shape=(nodes**2, len(ii)))
    kinetic = sym.T @ sparse.kronsum(sparse.csr_matrix(t), sparse.csr_matrix(t)) @ sym
    same = kinetic.toarray() + np.diag(1 / np.sqrt(1 + (x[ii] - x[jj]) ** 2))
    occ = np.eye(nodes)[ii] + np.eye(nodes)[jj]
    return {
        0: Block([[0]], np.zeros((1, nodes))),
        1: Block(t, np.eye(nodes)),
        2: Block(same, occ),
    }, mass


def interval_family(nodes, K):
    blocks, masses = zip(*(interval_blocks(nodes, k) for k in range(K)))
    patterns = occupations([2] * K, 2)
    return Family(patterns, [nodes] * K, local=blocks), masses


def full_model(local, spacing, *, local_grid=None, centers=None):
    nodes = local.sizes[0]
    K = len(local.sizes)
    n = nodes * K
    blocks = []
    addresses = []
    x = grid(nodes, 0)[0] if local_grid is None else local_grid
    for m in local.patterns:
        a, b = np.repeat(np.arange(K), m)
        if a == b:
            ii, jj = np.triu_indices(nodes)
            ham = local.local[a][2].h
        else:
            ii, jj = np.indices((nodes, nodes)).reshape(2, -1)
            kinetic = sparse.kronsum(
                sparse.csr_matrix(local.local[b][1].h),
                sparse.csr_matrix(local.local[a][1].h),
            )
            separation = (
                (b - a) * spacing if centers is None else centers[b] - centers[a]
            )
            distance = separation + x[jj] - x[ii]
            ham = kinetic.toarray() + np.diag(1 / np.sqrt(1 + distance**2))
        i = ii + a * nodes
        j = jj + b * nodes
        blocks.append(Block(ham, np.eye(n)[i] + np.eye(n)[j]))
        addresses.append((i, j))
    return Family(local.patterns, local.sizes, whole=blocks), addresses


def feasible_energy(full, addresses, target, v, law):
    # All sector ground orbitals can be chosen nonnegative. Their probability
    # mixture is a symmetric ordered pair distribution. Correct its one-body
    # marginals using the same stochastic transport on both coordinates.
    count = len(target)
    joint = np.zeros((count, count))
    for b, (i, j), weight in zip(full.whole, addresses, law):
        if weight <= 0:
            continue
        psi = b.ground(v, vector=True)[2]
        joint[i, j] += weight * psi**2 / 2
        joint[j, i] += weight * psi**2 / 2
    marginal = joint.sum(axis=1)
    move = np.eye(count)
    for sl in full.slices:
        old = marginal[sl]
        want = target[sl] / 2
        surplus = np.maximum(0, old - want)
        deficit = np.maximum(0, want - old)
        if deficit.sum() > 0 and surplus.sum() > 0:
            transfer = np.outer(deficit / deficit.sum(), surplus / old)
            move[sl, sl] += transfer - np.diag(surplus / old)
    corrected = move @ joint @ move.T
    residual = np.max(abs(2 * corrected.sum(axis=1) - target))
    energy = 0.0
    for b, (i, j) in zip(full.whole, addresses):
        amp = np.sqrt(np.maximum(0, corrected[i, j] * np.where(i == j, 1, 2)))
        energy += amp @ b.h @ amp
    assert residual < 2e-12
    return energy, residual


def initial_potential(fam, masses):
    return np.concatenate(
        [-(block[1].h @ np.sqrt(m)) / np.sqrt(m) for block, m in zip(fam.local, masses)]
    )


def main():
    cases = [(1.5, 0.5), (1.0, 1.0), (0.5, 0.5, 1.0), (0.7, 0.6, 0.7)]
    records = []
    for nodes in (7, 11, 17):
        for qs in cases:
            fam, masses = interval_family(nodes, len(qs))
            n = np.concatenate([q * m for q, m in zip(qs, masses)])
            tw = sum(
                q * np.sqrt(m) @ b[1].h @ np.sqrt(m)
                for q, m, b in zip(qs, masses, fam.local)
            )
            phi, v, _, res = invert(fam, n, initial_potential(fam, masses))
            assert res < 1e-8
            decoupled, addr = full_model(fam, np.inf)
            phic, vc, pic, _ = invert(decoupled, n, v)
            upper_inf, _ = feasible_energy(decoupled, addr, n, vc, pic)
            assert abs(phic - phi) < 2e-10 and upper_inf - phi < 2e-9
            if max(qs) <= 1:
                assert abs(phi - tw) < 3e-12
            last = np.inf
            for r in (4.0, 6.0, 10.0, 18.0, 34.0, 66.0, 130.0, 514.0):
                full, addr = full_model(fam, r)
                lower, v, pi, err = invert(full, n, v)
                upper, pres = feasible_energy(full, addr, n, v, pi)
                bound = 1 / np.sqrt(1 + (r - 2 * RADIUS) ** 2)
                assert upper - lower < 3e-8 and upper >= lower - 2e-11, (
                    qs,
                    nodes,
                    r,
                    upper - lower,
                    err,
                )
                assert phi - 2e-11 <= lower <= upper + 2e-11 <= phi + bound + 3e-10
                assert lower <= last + 1e-10
                last = lower
                records.append(
                    [
                        nodes,
                        str(qs),
                        r,
                        phi,
                        upper_inf,
                        tw,
                        lower,
                        upper,
                        err,
                        pres,
                        bound,
                        lower - phi,
                        r * (lower - phi),
                    ]
                )
            print(
                "nodes",
                nodes,
                "q",
                qs,
                "Phi",
                phi,
                "TW",
                tw,
                "last R*gap",
                records[-1][-1],
                flush=True,
            )
    with (OUT / "fragment_continuum.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "nodes_per_fragment",
                "charges",
                "R",
                "Phi_dual",
                "Phi_upper",
                "TW_grid",
                "full_dual",
                "full_feasible",
                "inversion_mass_error",
                "feasible_mass_error",
                "bound",
                "gap",
                "R_gap",
            ]
        )
        writer.writerows(records)
    print(
        "max primal-dual",
        max(r[7] - r[6] for r in records),
        "max density error",
        max(r[8] for r in records),
        "max Phi bracket",
        max(r[4] - r[3] for r in records),
    )
    figure(records, cases)


def figure(records, cases):
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(9, 6.3), layout="constrained")
    for ax, qs in zip(axes.flat, cases):
        sel = [r for r in records if r[0] == 17 and r[1] == str(qs)]
        r = np.array([s[2] for s in sel])
        phi = sel[0][3]
        ax.fill_between(
            r,
            phi,
            phi + np.array([s[10] for s in sel]),
            color="#d8e7e8",
            label="Fragment-law band",
        )
        ax.axhline(phi, color="#48555c", ls="--", label="Separated limit")
        ax.plot(
            r,
            [s[6] for s in sel],
            "o-",
            color="#92452f",
            ms=3.5,
            label="Full inversion",
        )
        ax.set(
            xscale="log",
            title="Charges " + ", ".join(f"{q:g}" for q in qs),
            xlabel="Center separation R",
            ylabel="Universal energy",
        )
    axes[0, 0].legend(fontsize=8)
    (OUT / "figs").mkdir(exist_ok=True)
    fig.savefig(OUT / "figs/fragment_law.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
