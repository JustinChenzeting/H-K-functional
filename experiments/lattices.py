"""HK2, ensemble convexity, pure searches and spin-density feasibility."""

import csv
from pathlib import Path

import numpy as np
from fock import Sector, constrained, ground, legendre
from scipy.linalg import eigh
from scipy.optimize import minimize

OUT = Path(__file__).resolve().parent


def outer_hk(h, occ, v, start):
    n_total = int(occ[0].sum())

    def fn(independent):
        n = np.r_[independent, n_total - independent.sum()]
        if min(n) <= 0 or max(n) >= 2:
            return 1e3 + 1e2 * np.sum((n - n.clip(1e-5, 2 - 1e-5)) ** 2), 200 * (
                (n - n.clip(1e-5, 2 - 1e-5))[:-1] - (n - n.clip(1e-5, 2 - 1e-5))[-1]
            )
        f, w, _ = legendre(h, occ, n)
        return f + v @ n, (v[:-1] - v[-1]) - w[:-1]

    solved = minimize(
        fn, start[:-1], method="BFGS", jac=True, options={"maxiter": 80, "gtol": 2e-8}
    )
    return solved.fun, solved.x


def spin_test(rng):
    for sites in [3, 4]:
        system = Sector(sites, sites)
        matrices = np.asarray(
            [
                [
                    system.one_body(2 * i + a, 2 * i + b)
                    for a in range(2)
                    for b in range(2)
                ]
                for i in range(sites)
            ]
        )
        fields = rng.normal(size=(sites, 2, 2)) + 1j * rng.normal(size=(sites, 2, 2))
        fields = (fields + fields.conj().transpose(0, 2, 1)) / 2
        ext = np.einsum("ik,ikab->ab", fields.reshape(sites, 4), matrices)
        min_eval, max_eval, max_err = 1.0, 0.0, 0.0
        for _ in range(16):
            psi = rng.normal(size=len(system.basis)) + 1j * rng.normal(
                size=len(system.basis)
            )
            psi /= np.linalg.norm(psi)
            # D_ab=<c_b† c_a>, so Tr(V D) is the external energy.
            dens = (
                np.einsum("a,ikab,b->ik", psi.conj(), matrices, psi)
                .reshape(sites, 2, 2)
                .transpose(0, 2, 1)
            )
            eig = np.linalg.eigvalsh(dens)
            min_eval = min(min_eval, eig.min())
            max_eval = max(max_eval, eig.max())
            err = max(
                abs(np.trace(dens, axis1=1, axis2=2).sum() - sites),
                abs(np.einsum("iab,iba", fields, dens) - np.vdot(psi, ext @ psi)),
            )
            max_err = max(max_err, err)
        print(
            "spin",
            sites,
            "eigen min/max",
            min_eval,
            max_eval,
            "max trace/energy error",
            max_err,
        )
        assert min_eval >= -1e-13 and max_eval <= 1 + 1e-13 and max_err < 1e-12


def main():
    rng = np.random.default_rng(230948)
    rows = []
    midpoint_slacks = []
    expectation_errors = []
    for sites in (3, 4):
        for particles in (2, 3):
            for ring in (False, True):
                sector = Sector(sites, particles, ring)
                occ = sector.occ
                h = sector.interaction(2.3)
                v1 = np.array([0.83, -0.91, 0.37, -0.62])[:sites]
                v1 = v1 - v1[-1]
                v2 = np.array([-0.74, 0.56, 0.77, -0.26])[:sites]
                v2 = v2 - v2[-1]
                e1, n1, psi1 = ground(h, occ, v1)
                e2, n2, _ = ground(h, occ, v2)
                f1 = e1 - v1 @ n1
                f2 = e2 - v2 @ n2
                expectation_errors.append(abs(psi1 @ h @ psi1 - f1))
                midpoint_f, _, _ = legendre(h, occ, (n1 + n2) / 2)
                midpoint_slacks.append((f1 + f2) / 2 - midpoint_f)
                mixed = 0.4 * n1 + 0.6 * n2
                e_hk, nopt = outer_hk(h, occ, v1, n2)
                hk_err = abs(e_hk - e1)
                # Exact ground-manifold ensemble at zero external potential.
                energies, vecs = eigh(h)
                deg = np.count_nonzero(abs(energies - energies[0]) < 1e-10)
                basis = vecs[:, :deg]
                # Full-rank ensemble on the ground subspace, independent of the
                # arbitrary eigenvector basis returned for a repeated eigenvalue.
                weights = np.exp(occ @ np.linspace(-0.7, 0.9, sites))
                compressed = basis.T @ (weights[:, None] * basis)
                dm = basis @ compressed @ basis.T / np.trace(compressed)
                ng = np.diag(dm) @ occ
                for label, target in [
                    ("v1", n1),
                    ("v2", n2),
                    ("mixture", mixed),
                    ("degenerate", ng),
                ]:
                    fl, _, _ = legendre(h, occ, target)
                    if label == "degenerate":
                        fl = max(fl, energies[0])
                    pu, res, energies_feas = constrained(h, occ, target, rng, starts=4)
                    slack = 0.4 * f1 + 0.6 * f2 - fl if label == "mixture" else np.nan
                    rows.append(
                        [
                            sites,
                            particles,
                            ring,
                            label,
                            deg,
                            fl,
                            pu,
                            pu - fl,
                            res,
                            hk_err,
                            slack,
                            len(energies_feas),
                            np.max(abs(nopt - n1[:-1])),
                            *target,
                            *([""] * (4 - sites)),
                        ]
                    )
                    print(
                        sites,
                        particles,
                        ring,
                        label,
                        "gap",
                        f"{pu - fl:.3g}",
                        "HK",
                        f"{hk_err:.3g}",
                        "Jensen",
                        f"{slack:.5g}",
                        flush=True,
                    )
    with (OUT / "lattices.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "L",
                "N",
                "ring",
                "density",
                "ground_degeneracy",
                "F_dual",
                "F_pure",
                "gap",
                "residual",
                "HK2_error",
                "Jensen_slack",
                "feasible_starts",
                "outer_density_error",
                "n1",
                "n2",
                "n3",
                "n4",
            ]
        )
        writer.writerows(rows)
    print(
        "largest |pure-dual|",
        max(abs(r[7]) for r in rows),
        "HK2",
        max(r[9] for r in rows),
        "density residual",
        max(r[8] for r in rows),
        "minimum Jensen",
        min(r[10] for r in rows if r[3] == "mixture"),
    )
    assert max(abs(r[7]) for r in rows) < 3e-7
    assert max(r[9] for r in rows) < 2e-8
    assert min(r[10] for r in rows if r[3] == "mixture") >= -1e-9
    print(
        "L1 midpoint minimum slack",
        min(midpoint_slacks),
        "max ground expectation discrepancy",
        max(expectation_errors),
    )
    assert min(midpoint_slacks) >= -1e-9 and max(expectation_errors) < 1e-11
    spin_test(rng)


if __name__ == "__main__":
    main()
