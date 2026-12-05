"""Half-filled open Hubbard chains with local fields against a spin Hamiltonian."""

import csv
from itertools import pairwise
from pathlib import Path

import numpy as np
from fock import Sector
from scipy import sparse
from scipy.sparse.linalg import eigsh

OUT = Path(__file__).resolve().parent


def spins(sites, field):
    # Bit one denotes up. The constant -1/4 per bond is included.
    mat = np.zeros((2**sites, 2**sites))
    for state in range(2**sites):
        for i, (hx, hz) in enumerate(field):
            sign = 1 if state >> i & 1 else -1
            mat[state, state] += hz * sign / 2
            mat[state ^ (1 << i), state] += hx / 2
        for i in range(sites - 1):
            if ((state >> i) ^ (state >> (i + 1))) & 1:
                mat[state, state] -= 0.5
                mat[state ^ (3 << i), state] += 0.5
    return np.linalg.eigvalsh(mat)[0]


def main():
    rng = np.random.default_rng(501)
    rows = []
    for sites in (4, 5, 6):
        system = Sector(sites, sites)
        field = np.column_stack(
            [0.13 * np.cos(np.arange(sites) + 0.2), 0.24 * (-1.0) ** np.arange(sites)]
        )
        spin = spins(sites, field)
        hopp = sparse.csr_matrix(system.T)
        field_h = sparse.csr_matrix(hopp.shape)
        for i, (hx, hz) in enumerate(field):
            flip = sparse.csr_matrix(system.one_body(2 * i, 2 * i + 1))
            sz = [
                ((s >> (2 * i) & 1) - (s >> (2 * i + 1) & 1)) / 2 for s in system.basis
            ]
            field_h += hx * (flip + flip.T) / 2 + sparse.diags(hz * np.array(sz))
        seed = rng.normal(size=len(system.basis))
        data = []
        for u in (20, 40, 80, 160, 320):
            j = 4 / u
            full = hopp + sparse.diags(u * system.double, dtype=float) + j * field_h
            e, v = eigsh(
                full, k=1, which="SA", v0=seed, tol=8e-14, ncv=64, maxiter=20000
            )
            residual = np.linalg.norm(full @ v[:, 0] - e[0] * v[:, 0])
            err = e[0] - j * spin
            data.append((u, err))
            rows.append([sites, u, e[0], j * spin, err, u**3 * err, residual])
        powers = [np.log2(abs(x[1] / y[1])) for x, y in pairwise(data)]
        print(
            sites,
            "U^3 error",
            [round(u**3 * err, 7) for u, err in data],
            "exponents",
            powers,
            "max eigen residual",
            max(row[-1] for row in rows if row[0] == sites),
        )
        assert (
            abs(powers[-1] - 3) < 0.012
            and max(row[-1] for row in rows if row[0] == sites) < 1e-9
        )
    with (OUT / "superexchange.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "L",
                "U",
                "E_Hubbard",
                "E_Heisenberg",
                "signed_error",
                "U3_error",
                "residual",
            ]
        )
        writer.writerows(rows)


if __name__ == "__main__":
    main()
