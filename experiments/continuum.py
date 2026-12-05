"""Dirichlet finite differences for one and two particles in Hartree units."""

import numpy as np
from scipy import sparse
from scipy.integrate import quad
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import root


def one_particle():
    rng = np.random.default_rng(3029)
    L = 8.0
    for sample in range(4):
        coeff = rng.normal(size=4) * np.array([0.18, 0.12, 0.08, 0.06])
        freq = np.arange(1, 5) * 2 * np.pi / L

        def amplitude(x, freq=freq, coeff=coeff):
            s = np.sin(np.pi * x / L)
            c = np.cos(np.pi * x / L)
            phase = freq * x
            env = np.exp(coeff @ np.cos(phase))
            return s * env, env * (np.pi / L * c - s * ((coeff * freq) @ np.sin(phase)))

        norm = quad(lambda x: amplitude(x)[0] ** 2, 0, L, epsabs=1e-13, epsrel=1e-13)[0]
        tw = quad(lambda x: amplitude(x)[1] ** 2, 0, L, epsabs=1e-13, epsrel=1e-13)[
            0
        ] / (2 * norm)
        errors = []
        dual_errors = []
        nerr = []
        opposite_err = []
        for intervals in [64, 128, 256, 512]:
            h = L / intervals
            psi = np.array([amplitude(x)[0] for x in h * np.arange(1, intervals)])
            psi /= np.linalg.norm(psi)
            padded = np.r_[0.0, psi, 0.0]
            kinetic = -(padded[2:] - 2 * psi + padded[:-2]) / (2 * h * h)
            v = -kinetic / psi
            v -= v.mean()
            evals, vecs = eigh_tridiagonal(
                1 / h**2 + v,
                np.full(len(psi) - 1, -0.5 / h**2),
                select="i",
                select_range=(0, 0),
            )
            dual = evals[0] - v @ (psi**2)
            discrete_tw = np.sum(np.diff(padded) ** 2) / (2 * h * h)
            doubled = np.sqrt(2 * (padded**2))
            opposite_err.append(
                abs(np.sum(np.diff(doubled) ** 2) / (2 * h * h) - 2 * (psi @ kinetic))
            )
            errors.append(abs(dual - tw))
            dual_errors.append(abs(dual - discrete_tw))
            nerr.append(max(abs(psi**2 - vecs[:, 0] ** 2)))
        print("K1 opposite spins doubled-density error", max(opposite_err))
        assert max(opposite_err) < 1e-12
        ratios = np.array(errors[:-1]) / errors[1:]
        print(
            "N=1",
            sample,
            "TW",
            tw,
            "discretization",
            errors,
            "ratios",
            ratios,
            "max discrete dual error",
            max(dual_errors),
            "max mass error",
            max(nerr),
        )
        assert max(dual_errors) < 6e-12 and max(nerr) < 5e-13 and np.min(ratios) > 3.8


def two_particle(nodes):
    h = 12 / (nodes + 1)
    x = -6 + h * np.arange(1, nodes + 1)
    kinetic = (
        sparse.diags(
            [-0.5 * np.ones(nodes - 1), np.ones(nodes), -0.5 * np.ones(nodes - 1)],
            [-1, 0, 1],
        )
        / h**2
    )
    w = 1 / np.sqrt(1 + (x[:, None] - x[None, :]) ** 2)
    full_h = sparse.kronsum(kinetic, kinetic) + sparse.diags(w.ravel())
    pairs = list(zip(*np.triu_indices(nodes)))
    rows = []
    cols = []
    data = []
    occ = np.zeros((len(pairs), nodes))
    for k, (i, j) in enumerate(pairs):
        occ[k, i] += 1
        occ[k, j] += 1
        if i == j:
            rows.append(i * nodes + j)
            cols.append(k)
            data.append(1.0)
        else:
            rows.extend([i * nodes + j, j * nodes + i])
            cols.extend([k, k])
            data.extend([2**-0.5] * 2)
    singlet = sparse.csr_matrix((data, (rows, cols)), shape=(nodes**2, len(pairs)))
    h0 = (singlet.T @ full_h @ singlet).toarray()
    wanted = 0.033 * x * x + 0.17 * np.sin(0.77 * x) + 0.08 * np.cos(1.1 * x)
    wanted -= wanted[-1]

    def solve(v, only=False):
        ham = h0 + np.diag(occ @ v)
        if only:
            vals, vecs = eigh(ham, subset_by_index=[0, 0])
        else:
            vals, vecs = eigh(ham)
        psi = vecs[:, 0]
        return vals, vecs, (psi * psi) @ occ

    eig, states, target = solve(wanted, True)
    reference = states[:, 0] @ h0 @ states[:, 0]

    def equations(independent):
        vals, vec, n = solve(np.r_[independent, 0.0])
        transition = (occ[:, :-1] * vec[:, 0, None]).T @ vec[:, 1:]
        response = -2 * (transition / (vals[1:] - vals[0])) @ transition.T
        return (n - target)[:-1], response

    # Zero density gradient and concavity certify a global Lieb maximizer.
    # A linear homotopy in density keeps Newton steps in the inversion basin.
    anchor = solve(np.zeros(nodes), True)[2]
    final_target = target.copy()
    v = np.zeros(nodes - 1)
    for step in np.linspace(0.2, 1, 5):
        target = (1 - step) * anchor + step * final_target
        opt = root(equations, v, jac=True, method="hybr", options={"xtol": 1e-10})
        v = opt.x
        assert max(abs(opt.fun)) < 1e-11
    recovered = np.r_[v, 0.0]
    eig, _, density = solve(recovered, True)
    dual = eig[0] - recovered @ final_target
    print(
        "N=2 nodes",
        nodes,
        "dx",
        h,
        "F Leg",
        dual,
        "T+W",
        reference,
        "error",
        abs(dual - reference),
        "mass infinity error",
        np.max(abs(density - final_target)),
        "potential error",
        max(abs(recovered - wanted)),
    )
    assert abs(dual - reference) < 1e-11 and max(abs(density - final_target)) < 1e-11


if __name__ == "__main__":
    one_particle()
    for nodes in (17, 25, 33):
        two_particle(nodes)
