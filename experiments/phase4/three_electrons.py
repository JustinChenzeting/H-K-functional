"""Matched-density Lieb searches and reconstructed Q for three 1D electrons."""
import csv
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import solve
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh


def grid_model(m, gamma, long_hops):
    length = 4 / gamma
    h = length / (m + 1)
    sites = np.arange(1, m + 1)
    x = h * sites
    orbitals = np.sqrt(2 / (m + 1)) * np.sin(np.pi * np.outer(sites, [1, 2]) / (m + 1))
    target = 2 * orbitals[:, 0]**2 + orbitals[:, 1]**2

    lap = sparse.diags([-np.ones(m - 1), 2 * np.ones(m), -np.ones(m - 1)],
                       [-1, 0, 1], format="csr") / (2 * h**2)
    if long_hops:
        # Mean of the h and 2h centered Laplacians, with odd Dirichlet extension.
        lap = lap - (h**2 / 4) * (lap @ lap)
    kinetic = sparse.kronsum(sparse.kronsum(lap, lap), lap, format="csr")
    coords = np.indices((m, m, m)).reshape(3, -1).T
    repulsion = sum(1 / np.sqrt(1 + (x[coords[:, i]] - x[coords[:, j]])**2)
                    for i, j in ((0, 1), (0, 2), (1, 2)))
    return target, kinetic + sparse.diags(repulsion), coords, h


def sector(coords, m, fermionic):
    """Isometric expansion from normalized configurations to labelled triples."""
    if fermionic:
        i, j, k = coords.T
        keep = i != j
        labels = np.stack((np.minimum(i, j), np.maximum(i, j), k), axis=1)[keep]
        signs = np.sign(j[keep] - i[keep])
    else:
        keep = np.ones(len(coords), dtype=bool)
        labels = np.sort(coords, axis=1)
        signs = np.ones(len(labels))
    configs, index, sizes = np.unique(labels, axis=0, return_inverse=True, return_counts=True)
    lift = sparse.csr_matrix((signs / np.sqrt(sizes[index]), (np.flatnonzero(keep), index)),
                             shape=(len(keep), len(configs)))
    # COO -> CSR sums repeated site occupations.
    rows = np.repeat(np.arange(len(configs)), 3)
    occ = sparse.csr_matrix((np.ones(len(rows)), (rows, configs.ravel())),
                            shape=(len(configs), m))
    return lift, occ


def match_density(ground, occ, target):
    """Exponential reweighting preserves symmetry, signs and support."""
    probabilities = ground**2
    for _ in range(8):
        density = np.asarray(occ.T @ probabilities)
        residual = target - density
        if max(abs(residual)) < 2e-14:
            return np.sign(ground) * np.sqrt(probabilities)
        second = (occ.T @ occ.multiply(probabilities[:, None])).toarray()
        jacobian = second - np.outer(density, density)
        # Particle number fixes one gauge direction.
        delta = solve(jacobian[:-1, :-1], residual[:-1], assume_a="pos")
        probabilities *= np.exp(occ[:, :-1] @ delta)
        probabilities /= probabilities.sum()
    raise RuntimeError("Density reweighting did not converge")


def lieb_search(ham, occ, target, energy_scale):
    """Maximize E(v) - v.n. Bound F independently with a feasible trial."""
    m = len(target)
    modes = np.arange(1, (m + 1) // 2)
    # Reflection averaging preserves or increases the dual at this even density.
    basis = np.cos(2 * np.pi * np.outer(np.arange(m) + 0.5, modes) / m) * modes
    scaled = ham / energy_scale
    rng = np.random.default_rng(99231)
    previous = rng.normal(size=ham.shape[0])

    def objective(coefficients):
        nonlocal previous
        v = basis @ coefficients
        matrix = scaled + sparse.diags(occ @ v)
        e, vectors = eigsh(matrix, k=1, which="SA", v0=previous, tol=3e-13)
        previous = vectors[:, 0]
        density = occ.T @ previous**2
        return v @ target - e[0], (target - density) @ basis

    fit = minimize(objective, np.zeros(len(modes)), jac=True, method="BFGS",
                   options={"gtol": 2e-10, "maxiter": 200})
    coefficients = fit.x
    gradient = objective(coefficients)[1]
    if max(abs(gradient)) > 1e-11:
        # Near stationarity the energy line search can stop at roundoff before
        # the ground density converges. Refine the density equation directly.
        steps = 1e-5 * np.eye(len(modes))
        response = np.column_stack([(objective(coefficients + step)[1] - gradient) / 1e-5
                                    for step in steps])
        coefficients = coefficients - solve(response, gradient)
    v = energy_scale * (basis @ coefficients)
    matrix = ham + sparse.diags(occ @ v)
    energies, vectors = eigsh(matrix, k=2, which="SA", v0=rng.normal(size=len(previous)),
                              tol=8e-14)
    ground = vectors[:, 0]
    residual = float(max(abs(occ.T @ ground**2 - target)))
    feasible = match_density(ground, occ, target)
    dual = energies[0] - v @ target
    upper = feasible @ (ham @ feasible)
    eigen_residual = np.linalg.norm(matrix @ ground - energies[0] * ground)
    if (abs(upper - dual) > 2e-9 or residual > 1e-10 or
            eigen_residual > 2e-9 or energies[1] - energies[0] < 1e-6):
        raise ArithmeticError((fit.message, dual, upper, residual, eigen_residual))
    return ground, dual, upper, residual, eigen_residual


def compare(m, gamma, long_hops=True):
    target, full, coords, h = grid_model(m, gamma, long_hops)
    row = dict(nodes=m, gamma=gamma, h=h, stencil="mixed" if long_hops else "nearest")
    for fermionic, prefix in ((True, "f"), (False, "b")):
        lift, occ = sector(coords, m, fermionic)
        ham = (lift.T @ full @ lift).tocsr()
        ground, dual, upper, residual, eigen_residual = lieb_search(ham, occ, target, gamma**2)
        row.update({prefix + "_dual": dual, prefix + "_upper": upper,
                    prefix + "_raw_density_error": residual,
                    prefix + "_eigen_residual": eigen_residual})
        if fermionic:
            u = lift @ ground
            sqrt_q = np.sqrt(2) * np.maximum(u, 0)
            q = sqrt_q.reshape(m, m, m)**2
            q_density = q.sum(axis=(1, 2)) + q.sum(axis=(0, 2)) + q.sum(axis=(0, 1))
            fisher = sqrt_q @ (full @ sqrt_q)
            row.update(fisher_q=fisher, f_dual_minus_fisher_q=dual - fisher,
                       f_state_minus_fisher_q=u @ (full @ u) - fisher,
                       q_density_error=max(abs(q_density - target)),
                       q_mass_error=abs(q.sum() - 1),
                       q_exchange_overlap=np.sum(q * q.swapaxes(0, 1)))
    row["gap_lower"] = row["f_dual"] - row["b_upper"]
    row["gap_upper"] = row["f_upper"] - row["b_dual"]
    if (row["gap_lower"] <= 0 or row["q_density_error"] >= 1e-10 or
            row["q_mass_error"] >= 2e-12 or row["q_exchange_overlap"] != 0):
        raise ArithmeticError(row)
    return row


if __name__ == "__main__":
    with Path(__file__).with_name("three_electrons.csv").open("w", newline="") as out:
        cases = [(15, 1, False)]
        cases += [(m, gamma, True) for gamma in (1, 2, 4) for m in (7, 11, 15, 23, 31)]
        for number, args in enumerate(cases):
            row = compare(*args)
            if number == 0:
                writer = csv.DictWriter(out, fieldnames=row)
                writer.writeheader()
            writer.writerow(row)
            out.flush()
            print(row["nodes"], row["gamma"], row["stencil"], row["gap_lower"],
                  row["f_dual_minus_fisher_q"], flush=True)
