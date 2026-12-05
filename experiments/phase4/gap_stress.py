"""[Numerical only] Fixed-density, 1D three-electron/boson gap stress test."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import eigh_tridiagonal, null_space
from scipy.optimize import linprog, minimize
from scipy.sparse.linalg import eigsh, spsolve

from three_electrons import grid_model, match_density, sector


FAMILIES = {'dips': (0.5, 0.05, 0.005), 'core': (1.5, 2.5, 3.5),
            'cloud': (1.0, 0.65, 0.4), 'barrier': (0.2, 0.01, 0.0001)}
OUT = Path(__file__).with_name('gap_stress.csv')


def profile(x, family, p):
    envelope = np.cos(np.pi*x/8)**2

    def normalized(shape, mass):
        raw = envelope * shape
        return mass * raw / raw.sum()

    if family == 'core':
        # Fix the integrated charges of the two components independently.
        return (normalized(np.exp(-0.5*((x+1)/0.8)**2), 2)
                + normalized(np.exp(-0.5*((x+1-p)/0.7)**2), 1))
    if family == 'cloud':
        return (normalized(np.exp(-0.5*(x/p)**2), 1)
                + normalized(np.exp(-0.5*(x/1.8)**2), 2))
    if family == 'barrier':
        t = np.clip((abs(x)-0.6)/0.8, 0, 1)
        opening = t*t*(3-2*t)
        return normalized((np.sqrt(p)+(1-np.sqrt(p))*opening)**2, 3)
    # Compact cosine notches at -2, 0 and 2, of fixed half-width one.
    r = np.min(abs(x[:, None]-np.array([-2, 0, 2])), axis=1)
    notch = (1+np.cos(np.pi*np.minimum(r, 1)))/2
    return normalized((1-(1-np.sqrt(p))*notch)**2, 3)


def systems(nodes):
    _, full, coords, h = grid_model(nodes, 0.5, False)
    x = h*np.arange(1, nodes+1)-4
    interaction = sum(1/np.sqrt(1+(x[coords[:, i]]-x[coords[:, j]])**2)
                      for i,j in ((0,1),(0,2),(1,2)))
    kinetic = full-sparse.diags(interaction)
    models = []
    for fermionic in (False, True):
        lift, occ = sector(coords, nodes, fermionic)
        T = (lift.T @ kinetic @ lift).tocsr()
        edges = T.tocoo()
        assert np.all(edges.data[edges.row != edges.col] <= 0)
        W = np.asarray(lift.power(2).T @ interaction)
        models.append((T, W, occ))
    return x, h, models


def potential_basis(n, h, even=False):
    # Whiten the free potentials using the Hessian of the discrete T_W.
    contrast = null_space(np.ones((1,len(n))))
    if even:
        pairs = np.eye(len(n))[:, : (len(n)+1)//2]
        mirror = pairs+pairs[::-1]
        mirror /= np.linalg.norm(mirror,axis=0)
        contrast = mirror @ null_space(mirror.sum(axis=0,keepdims=True))
    root = np.sqrt(n)
    diagonal = (np.r_[0,root[:-1]] + np.r_[root[1:],0]) / (4*h*h*root**3)
    off = -1/(4*h*h*root[1:]*root[:-1])
    metric = np.diag(diagonal)+np.diag(off,1)+np.diag(off,-1)
    return contrast @ np.linalg.cholesky(contrast.T @ metric @ contrast + np.eye(contrast.shape[1]))


def solve_sector(model, n, coupling, basis, start, gtol):
    T, W, occ = model
    ham = T + sparse.diags(coupling*W, format='csr')
    state = np.ones(T.shape[0])

    def evaluate(c):
        nonlocal state
        v = start+basis@c
        H = ham+sparse.diags(occ@v,format='csr')
        seed = abs(state) + 1e-5/np.sqrt(state.size)
        e, vec = eigsh(H,k=1,which='SA',v0=seed,tol=3e-13,maxiter=10000)
        state = vec[:,0]
        density = occ.T @ state**2
        return float(v@n-e[0]), (n-density)@basis

    fit = minimize(evaluate,np.zeros(basis.shape[1]),jac=True,method='BFGS',
                   options={'gtol':gtol,'maxiter':300})
    evaluate(fit.x)
    v = start+basis@fit.x
    H = ham+sparse.diags(occ@v,format='csr')
    e = float(state@(H@state))
    eigen_residual = float(np.linalg.norm(H@state-e*state))
    raw = max(abs(occ.T@state**2-n))
    try:
        feasible = match_density(state,occ,n)
    except (RuntimeError, ValueError, np.linalg.LinAlgError) as err:
        raise ArithmeticError((coupling,fit.message,raw,eigen_residual)) from err
    matched = max(abs(occ.T@feasible**2-n))
    upper = float(feasible@(ham@feasible))
    # The open-chain sector matrices have nonpositive off-diagonal entries.
    # Any positive witness y yields lambda_min(H) >= min_i (Hy)_i/y_i.
    # The shift just constructs that witness; the component ratios are checked.
    for shift in (1e-9,1e-7,1e-5):
        witness = spsolve(H-sparse.eye(H.shape[0],format='csr')*(e-shift),np.ones(H.shape[0]))
        if np.min(witness)>0:
            lower = float(np.min((H@witness)/witness)-v@n-1e-11)
            break
    else:
        raise ArithmeticError('Could not enclose the lowest eigenvalue')
    if matched>3e-13 or not -1e-10<=upper-lower<2e-6 or eigen_residual>1e-7:
        raise ArithmeticError((fit.message, raw, matched, upper-lower, eigen_residual))
    return (e-v@n, lower, upper, raw, matched, eigen_residual),v


def classical_slope(model, target, even):
    _, interaction, occupations = model
    transport = linprog(interaction, A_eq=occupations.T, b_eq=target,
                        bounds=(0, None), method="highs")
    if not transport.success:
        raise ArithmeticError(transport.message)
    slope = -transport.eqlin.marginals
    if even:
        slope = (slope + slope[::-1]) / 2
    return slope - slope.mean()


def sweep(nodes, x, h, models, family, parameter, couplings, tolerance):
    n = profile(x, family, parameter)
    if not (min(n) > 0 and max(n) < 2 and abs(sum(n) - 3) < 1e-12):
        raise ValueError("Unrepresentable target")
    root = np.r_[0, np.sqrt(n), 0]
    tf = sum(n**3) / h**2
    tw = sum(np.diff(root)**2) / (2*h**2)
    basis = potential_basis(n, h)
    free = np.diff(root, 2) / (2*h*h*root[1:-1])
    starts = [free.copy(), free.copy()]
    even = np.allclose(n, n[::-1], atol=1e-14, rtol=0)
    slopes = None
    previous = 0

    for coupling in couplings:
        if coupling >= 128 and slopes is None:
            slopes = [classical_slope(model, n, even) for model in models]
            basis = potential_basis(n, h, even)
            starts = [free.copy(), free.copy()]
            previous = 0
        results = []
        for j, model in enumerate(models):
            initial = starts[j]
            if slopes is not None:
                initial = initial + (coupling-previous)*slopes[j]
                if even:
                    initial = (initial + initial[::-1]) / 2
            result, starts[j] = solve_sector(model, n, coupling, basis, initial, tolerance)
            results.append(result)
        previous = coupling
        boson, fermion = results
        lo = (fermion[1] - boson[2]) / (tf + tw)
        hi = (fermion[2] - boson[1]) / (tf + tw)
        if hi < -1e-8 or (coupling == 0 and abs(boson[0]-tw) > 1e-8):
            raise ArithmeticError((nodes, family, parameter, coupling, lo, hi, boson[0], tw))
        if coupling == 0:
            v = starts[1]
            orbitals = eigh_tridiagonal(v + 1/h**2, np.full(nodes - 1, -0.5/h**2),
                                        eigvals_only=True, select='i', select_range=(0, 1))
            one_body_dual = 2*orbitals[0] + orbitals[1] - v@n
            if abs(one_body_dual-fermion[0]) > 1e-8:
                raise ArithmeticError(('free-fermion control', one_body_dual, fermion[0]))
        yield [nodes, h, family, parameter, coupling, tolerance, tf, tw, *boson, *fermion, lo, hi]


BASE = (0, 1, 4, 16, 64)


def settings(args):
    if not args.campaign:
        for nodes in args.nodes:
            for family in args.family:
                for p in FAMILIES[family] if args.parameter is None else args.parameter:
                    yield nodes, family, p, args.gtol, args.couplings
        return
    for nodes in (15, 23):
        for family, parameters in FAMILIES.items():
            for p in parameters:
                yield nodes, family, p, 1e-8, BASE
    yield 15, 'cloud', 0.4, 1e-8, (256, 1024)
    for family, p in [('dips', 0.005), ('core', 1.5), ('cloud', 0.4), ('barrier', 0.0001)]:
        yield 23, family, p, 1e-8, (256, 1024)
    yield 31, 'dips', 0.005, 1e-8, (*BASE, 1024)
    yield 31, 'core', 1.5, 1e-8, (0, 64)
    yield 31, 'cloud', 1, 1e-8, (0, 64)
    yield 31, 'cloud', 0.4, 1e-8, (1024,)
    yield 31, 'barrier', 0.0001, 1e-8, (0, 64)
    yield 39, 'cloud', 1, 1e-8, (0,)
    yield 39, 'dips', 0.005, 1e-8, (1024,)
    yield 23, 'dips', 0.005, 1e-11, (1024,)
    yield 23, 'cloud', 1, 1e-11, (0, 64)
    yield 23, 'barrier', 0.0001, 1e-11, (0, 64)


def run(args):
    existing = set()
    if args.output.exists():
        with args.output.open() as inp:
            for row in csv.DictReader(inp):
                existing.add((int(row['nodes']), row['family'], float(row['parameter']),
                              float(row['lambda']), float(row['gtol'])))
    columns = ['nodes', 'h', 'family', 'parameter', 'lambda', 'gtol', 'TF', 'TW']
    quantities = ['dual', 'lower', 'upper', 'raw_mass_err', 'matched_mass_err', 'eig_residual']
    columns += [f'{tag}_{q}' for tag in ('B', 'F') for q in quantities] + ['ratio_lo', 'ratio_hi']
    last_grid = None
    with args.output.open('a', newline='') as out:
        writer = csv.writer(out)
        if out.tell() == 0:
            writer.writerow(columns)
        for nodes, family, p, tolerance, couplings in settings(args):
            pending = sorted(c for c in couplings if (nodes, family, p, c, tolerance) not in existing)
            if not pending:
                continue
            if last_grid != nodes:
                x, h, models = systems(nodes)
                last_grid = nodes
            for row in sweep(nodes, x, h, models, family, p, pending, tolerance):
                writer.writerow(row)
                out.flush()
                print(nodes, family, p, row[4], f'{row[-2]:.8g}..{row[-1]:.8g}', flush=True)
                existing.add((nodes, family, p, row[4], tolerance))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--campaign', action='store_true', help='Run the complete reported study.')
    ap.add_argument('--nodes', nargs='+', type=int, default=[15, 23])
    ap.add_argument('--family', nargs='+', choices=FAMILIES, default=list(FAMILIES))
    ap.add_argument('--parameter', nargs='+', type=float)
    ap.add_argument('--couplings', nargs='+', type=float, default=BASE)
    ap.add_argument('--gtol', type=float, default=1e-8)
    ap.add_argument('--output', type=Path, default=OUT)
    run(ap.parse_args())
