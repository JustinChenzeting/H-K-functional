"""[Numerical only] Bosonic fixed-density search on the phase-4 soft-Coulomb chain.

solve(masses, coupling, cutoff=None) returns (summary, configurations, probabilities).
masses are positive site occupations on the open Dirichlet interval (-4, 4).
Each sorted configuration is a single occupation-basis state, so its probability
already includes every permutation. The cutoff is a physical length (default h).
"""
import argparse
import csv
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'phase4'))
from gap_stress import FAMILIES, potential_basis, profile, solve_sector
from three_electrons import match_density


def boson_model(nodes, particles, h):
    states = list(combinations_with_replacement(range(nodes), particles))
    index = {state: i for i, state in enumerate(states)}
    configs = np.array(states)
    rows = np.repeat(np.arange(len(states)), particles)
    occ = sparse.csr_matrix((np.ones(rows.size), (rows, configs.ravel())),
                            shape=(len(states), nodes))
    source, dest, hopping = [], [], []
    for i, state in enumerate(states):
        for site in set(state):
            if site + 1 == nodes:
                continue
            neighbor = list(state)
            neighbor[neighbor.index(site)] += 1
            source.append(i)
            dest.append(index[tuple(sorted(neighbor))])
            hopping.append(-np.sqrt(state.count(site) * (1 + state.count(site+1))) / (2*h*h))
    forward = sparse.csr_matrix((hopping, (source, dest)), shape=(len(states), len(states)))
    kinetic = forward + forward.T + (particles/h**2) * sparse.eye(len(states), format='csr')
    distances = h * np.abs(configs[:, :, None] - configs[:, None, :])
    i, j = np.triu_indices(particles, k=1)
    interaction = (1 / np.sqrt(1 + distances[:, i, j]**2)).sum(axis=1)
    distances[:, np.arange(particles), np.arange(particles)] = np.inf
    nearest = np.sort(distances, axis=2)[:, :, :2]
    return (kinetic, interaction, occ), configs, nearest


def solve(masses, coupling, cutoff=None):
    n = np.asarray(masses, dtype=float)
    if n.ndim != 1 or n.size < 2 or not np.all(np.isfinite(n) & (n > 0)):
        raise ValueError('Supply at least two strictly positive, finite site masses.')
    particles = round(float(n.sum()))
    if particles not in (3, 4) or abs(n.sum() - particles) > 1e-13:
        raise ValueError('Site masses must sum to 3 or 4.')
    h = 8 / (len(n) + 1)
    cutoff = h if cutoff is None else cutoff
    if not np.isfinite(coupling) or coupling < 0 or not np.isfinite(cutoff) or cutoff <= 0:
        raise ValueError('Use finite coupling >= 0 and finite cutoff > 0.')
    model, configs, nearest = boson_model(len(n), particles, h)
    kinetic, interaction, occ = model
    root = np.r_[0, np.sqrt(n), 0]
    tw = np.sum(np.diff(root)**2) / (2*h*h)
    tf = np.sum(n**3) / h**2
    free = np.diff(root, 2) / (2*h*h*root[1:-1])
    fit, v = solve_sector(model, n, coupling, potential_basis(n, h), free, 1e-9)

    # Phase 4 returns its converged dual potential and energy bracket. Recover
    # the positive ground vector and its density-corrected trial for observables.
    ham = kinetic + sparse.diags(coupling * interaction)
    tilted = ham + sparse.diags(occ @ v)
    eig, vec = eigsh(tilted, k=2, which='SA', tol=3e-13,
                     v0=np.random.default_rng(5).normal(size=len(configs)))
    trial = match_density(abs(vec[:, 0]), occ, n)
    prob = trial**2
    upper = float(trial @ (ham @ trial))
    lower = fit[1]
    mass_err = float(np.max(abs(occ.T @ prob - n)))
    if (mass_err > 3e-13 or abs(prob.sum()-1) > 3e-13 or
            not -1e-10 <= upper-lower < 2e-6 or
            (coupling == 0 and abs(upper-tw) > 1e-8)):
        raise ArithmeticError(('recovered trial', mass_err, lower, upper, tw))
    # For a bounded diagonal test taking values in [0,1], each of the
    # matched trial and an exact constrained minimizer lies within
    # sqrt(excess/gap) in trace distance of the tilted ground state.
    # The gap is numerical; this is a sensitivity diagnostic.
    tilted_gap = float(eig[1]-eig[0])
    if tilted_gap <= 0:
        raise ArithmeticError('Lowest tilted spectral gap unresolved.')
    excess = max(0., upper-lower) + abs(v @ (occ.T @ prob-n))
    tv_estimate = min(1., 2*np.sqrt(excess / tilted_gap))
    report = dict(grade='[Numerical only]', N=particles, nodes=len(n), h=h,
                  coupling=coupling, B_dual=fit[0], B_lower=lower, B_upper=upper,
                  density_error=mass_err, tilted_gap=tilted_gap, tv_error_est=tv_estimate,
                  TF=tf, TW=tw, TF_plus_TW=tf+tw, cutoff=cutoff)
    for k in (1, 2):
        d = nearest[:, :, k-1]
        report[f'P_any_d{k}_zero'] = float(prob @ np.any(d == 0, axis=1))
        # Full support follows from irreducibility at finite dual potential.
        report[f'S{k}_raw'] = np.inf
        report[f'S{k}_cut'] = float(prob @ np.sum(1 / np.maximum(d, cutoff)**2, axis=1))
    return report, configs, prob


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--particles', nargs='+', type=int, choices=(3, 4), default=[3, 4])
    parser.add_argument('--nodes', type=int, default=7)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--masses', nargs='+', type=float, help='Infer N and grid size from site masses.')
    group.add_argument('--family', choices=FAMILIES, default='dips')
    parser.add_argument('--parameter', type=float, default=None)
    parser.add_argument('--couplings', type=float, nargs='+', default=[0, 4])
    parser.add_argument('--cutoff', type=float, help='Physical cutoff for inverse-square moments.')
    args = parser.parse_args()
    if args.masses is None:
        if args.nodes < 2:
            parser.error('Use at least two interior sites.')
        x = 8*np.arange(1, args.nodes+1)/(args.nodes+1) - 4
        p = FAMILIES[args.family][0] if args.parameter is None else args.parameter
        targets = [N/3 * profile(x, args.family, p) for N in args.particles]
    else:
        targets = [args.masses]
    writer = None
    for n in targets:
        for coupling in args.couplings:
            row, _, _ = solve(n, coupling, args.cutoff)
            if writer is None:
                writer = csv.DictWriter(sys.stdout, fieldnames=row.keys())
                writer.writeheader()
            writer.writerow(row)


if __name__ == '__main__':
    main()
