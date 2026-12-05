"""Fixed-density two-electron searches in a 4 by 3 bohr Dirichlet box."""
import csv
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.fft import dct, dstn
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh

from three_electrons import match_density

WIDTH, HEIGHT = 4.0, 3.0
FAMILY = {"f": (-1, True), "b": (1, False), "c": (1, True)}


def box(m):
    if m % 2:
        raise ValueError("Reflection reduction uses an even grid size")
    sites = np.arange(m * m).reshape(m, m)
    x, y = np.indices((m, m)).reshape(2, -1)
    hx, hy = WIDTH / (m + 1), HEIGHT / (m + 1)
    unit = sparse.diags([-np.ones(m-1), 2*np.ones(m), -np.ones(m-1)], [-1, 0, 1])
    kinetic = sparse.kronsum(unit / (2*hy**2), unit / (2*hx**2))
    distances_sq = (hx * (x[:, None] - x))**2 + (hy * (y[:, None] - y))**2
    ham = sparse.kronsum(kinetic, kinetic, format="csr")
    ham.setdiag(ham.diagonal() + (1 + distances_sq.ravel())**-0.5)
    return ham, sites


def symmetry_sector(full, sites, model):
    """Exchange, then simultaneous x/y reflection, in normalized orbit bases."""
    m = sites.shape[0]
    ns = sites.size
    exchange, forbid_diagonal = FAMILY[model]
    i, j = np.triu_indices(ns, k=int(forbid_diagonal))
    pair = np.arange(len(i))
    off = i != j
    norm = np.where(off, 2**-0.5, 1.)
    lift = sparse.csr_matrix((np.r_[norm, exchange * norm[off]],
                              (np.r_[i*ns+j, (j*ns+i)[off]], np.r_[pair, pair[off]])),
                             shape=(ns**2, len(pair)))
    unrestricted = (lift.T @ full @ lift).tocsr()
    lookup = np.empty((ns, ns), dtype=int)
    lookup[i, j] = lookup[j, i] = pair

    # The lowest fermionic pair is x-odd for this rectangle. Check that choice
    # against the full exchange sector at the final potential on every mesh.
    orbit, orientation = [], []
    for flip_x in (False, True):
        for flip_y in (False, True):
            image = sites[::(-1 if flip_x else 1), ::(-1 if flip_y else 1)].ravel()
            a, b = image[i], image[j]
            orbit.append(lookup[a, b])
            parity = -1 if (model == "f" and flip_x) else 1
            orientation.append(parity * np.where(a > b, exchange, 1))
    orbit = np.array(orbit)
    signs = np.array(orientation) * (orbit == np.min(orbit, axis=0))
    keep = abs(signs.sum(axis=0)) == np.count_nonzero(signs, axis=0)
    reps, index, sizes = np.unique(orbit.min(axis=0)[keep], return_inverse=True,
                                   return_counts=True)
    weights = np.sign(signs.sum(axis=0)[keep]) / np.sqrt(sizes[index])
    reflection = sparse.csr_matrix((weights, (pair[keep], index)), shape=(len(pair), len(reps)))
    projected = (reflection.T @ unrestricted @ reflection).tocsr()

    x, y = np.indices((m, m)).reshape(2, -1)
    quadrant = np.minimum(x, m-1-x) * (m//2) + np.minimum(y, m-1-y)
    cfg_sites = np.column_stack((quadrant[i[reps]], quadrant[j[reps]])).ravel()
    occ = sparse.csr_matrix((np.ones(len(cfg_sites)), (np.repeat(np.arange(len(reps)), 2),
                                                       cfg_sites)), shape=(len(reps), m*m//4))
    return projected, occ, unrestricted, quadrant[i], quadrant[j]


def lowest(matrix, start, tol=1e-11):
    energies, vecs = eigsh(matrix, which="SA", k=1, v0=start, tol=tol)
    return energies[0], vecs[:, 0]


def box_density(m):
    """Orthonormal sine coefficients of sqrt(site mass) of one reference state."""
    full, sites = box(m)
    ham, occ, _, _, _ = symmetry_sector(full, sites, "f")
    _, ground = lowest(ham, np.random.default_rng(76).normal(size=ham.shape[0]), tol=1e-13)
    quarter = (occ.T @ ground**2).reshape(m//2, m//2) / 4
    half = np.concatenate((quarter, quarter[:, ::-1]), axis=1)
    mass = np.concatenate((half, half[::-1]), axis=0)
    return dstn(np.sqrt(mass), type=1, norm="ortho")


def sampled_density(m, reference):
    orders = np.arange(1, len(reference)+1)
    x = np.arange(1, m//2 + 1) / (m + 1)
    sines = np.sqrt(2/(m+1)) * np.sin(np.pi * np.outer(x, orders))
    quadrant = 4 * (sines @ reference @ sines.T).ravel()**2
    mass_error = quadrant.sum() - 2
    return quadrant * (2 / quadrant.sum()), mass_error


def potential_basis(m, target):
    # Approximate inverse density response: the kinetic frequency weights high
    # spatial frequencies, and sqrt(n) compensates for low density at the wall.
    q = m // 2
    transform = dct(np.eye(q), type=2, axis=0, norm="ortho").T
    frequencies = 2 * (m+1) * np.sin(np.pi * np.arange(q)/m)
    scale = np.sqrt(1 + (frequencies[:, None]/WIDTH)**2 + (frequencies/HEIGHT)**2)
    return np.kron(transform, transform) * scale.ravel() / np.sqrt(target[:, None])


def solve_model(full, sites, target, model):
    ham, occ, unrestricted, oi, oj = symmetry_sector(full, sites, model)
    basis = potential_basis(len(sites), target)
    rng = np.random.default_rng(7641)
    previous = rng.normal(size=ham.shape[0])

    def dual_objective(theta):
        nonlocal previous
        v = basis @ theta
        matrix = ham.copy()
        matrix.setdiag(ham.diagonal() + occ @ v)
        energy, previous = lowest(matrix, previous, tol=2e-11)
        return v @ target - energy, (target - occ.T @ previous**2) @ basis

    fit = minimize(dual_objective, np.zeros(len(target)), jac=True, method="BFGS",
                   options={"gtol": 1e-8, "maxiter": 90})
    v = basis @ fit.x
    v -= np.mean(v)
    matrix = ham + sparse.diags(occ @ v)
    energy, ground = lowest(matrix, rng.normal(size=len(previous)), tol=1e-12)
    if model == "f":
        # Includes competing parities; no reflection or nodal assumption.
        all_energy, _ = lowest(unrestricted + sparse.diags(v[oi]+v[oj]),
                               rng.normal(size=len(oi)), tol=2e-11)
        if abs(all_energy-energy) > 1e-8:
            raise RuntimeError(("Wrong ground parity", len(sites), energy, all_energy))
        energy = all_energy
    feasible = match_density(ground, occ, target)
    dual, upper = energy - v @ target, feasible @ (ham @ feasible)
    data = dict(dual=dual, upper=upper, raw_site_error=max(abs(occ.T @ ground**2-target))/4,
                feasible_site_error=max(abs(occ.T @ feasible**2-target))/4,
                eigen_residual=np.linalg.norm(matrix @ ground-energy*ground), calls=fit.nfev)
    if abs(upper-dual) > 1e-8 or data["eigen_residual"] > 1e-8:
        raise RuntimeError((model, len(sites), fit.message, data))
    return data


def compare(m, reference):
    full, sites = box(m)
    target, mass_error = sampled_density(m, reference)
    row = dict(L=m, hx=WIDTH/(m+1), hy=HEIGHT/(m+1), quadrature_mass_error=mass_error)
    for model in FAMILY:
        result = solve_model(full, sites, target, model)
        row.update({model + "_" + key: value for key, value in result.items()})
    row["f_minus_b"] = row["f_dual"] - row["b_dual"]
    row["c_minus_b"] = row["c_dual"] - row["b_dual"]
    return row


if __name__ == "__main__":
    reference = box_density(24)
    with Path(__file__).with_name("coincidence_box.csv").open("w", newline="") as out:
        for m in (8, 10, 12, 14, 16, 18, 20, 22, 24):
            row = compare(m, reference)
            if m == 8:
                writer = csv.DictWriter(out, fieldnames=row)
                writer.writeheader()
            writer.writerow(row)
            out.flush()
            print(m, row["f_minus_b"], row["c_minus_b"], flush=True)
