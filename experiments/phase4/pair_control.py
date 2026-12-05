"""Two-electron Fisher primal versus independent spinful diagonalization."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fock import Sector


def pair_control(m):
    length = 4.0
    h = length / (m + 1)
    x = h * np.arange(1, m + 1) - length / 2
    v = 0.35 * x + 0.15 * x**2
    w = 1 / np.sqrt(1 + (x[:, None] - x)**2)

    # Independent reference, including all S_z sectors and both spin labels.
    fock = Sector(m, 2)
    kinetic = (fock.T / 2 + 2 * np.eye(len(fock.basis))) / h**2
    repulsion = ((fock.occ @ w * fock.occ).sum(axis=1) - 2) / 2
    ground, vectors = eigh(kinetic + np.diag(repulsion + fock.occ @ v),
                           subset_by_index=[0, 0])
    density = vectors[:, 0]**2 @ fock.occ
    dual = ground[0] - v @ density

    # Independent variables are sqrt(P_ij), i <= j. Fit row sums of P.
    upper = np.triu_indices(m)
    multiplicity = np.where(upper[0] == upper[1], 1.0, 2.0)
    incidence = np.zeros((m, len(multiplicity)))
    columns = np.arange(len(multiplicity))
    incidence[upper[0], columns] = 1
    incidence[upper[1], columns] = 1
    lap = sparse.diags([-np.ones(m - 1), 2 * np.ones(m), -np.ones(m - 1)],
                       [-1, 0, 1]).tocsr() / (2 * h**2)

    def objective(amplitudes):
        a = np.empty((m, m))
        a[upper] = a[upper[::-1]] = amplitudes
        ka = lap @ a
        ha = ka + ka.T + w * a
        return np.sum(a * ha), 2 * multiplicity * ha[upper]

    marginal = density / 2
    start = np.sqrt(np.outer(marginal, marginal)[upper])
    constraint = dict(type="eq", fun=lambda a: incidence @ (a**2) - marginal,
                      jac=lambda a: 2 * incidence * a)
    fit = minimize(objective, start, jac=True, constraints=[constraint],
                   bounds=[(0, None)] * len(start), method="SLSQP",
                   options={"ftol": 5e-14, "maxiter": 400})
    if not fit.success:
        raise RuntimeError(fit.message)
    residual = constraint["fun"](fit.x)
    row = dict(nodes=m, h=h, fisher_primal=fit.fun, fock_dual=dual,
               primal_minus_dual=fit.fun - dual, max_marginal_error=max(abs(residual)))
    if abs(row["primal_minus_dual"]) >= 1e-8 or max(abs(residual)) >= 1e-10:
        raise ArithmeticError(row)
    return row


if __name__ == "__main__":
    rows = [pair_control(m) for m in (7, 15)]
    with Path(__file__).with_name("pair_control.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)
