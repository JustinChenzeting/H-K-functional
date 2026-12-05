"""Harriman determinant for a Gaussian and exact spin-witness rounding."""

from itertools import product

import numpy as np
import sympy as sp
from fock import Sector, hopping
from scipy.integrate import quad_vec
from scipy.special import erf


def gaussian():
    for n in (2, 3, 4):
        ks = np.arange(n) - (n - 1) / 2

        def values(z, ks=ks):
            density = np.exp(-z * z) / np.sqrt(np.pi)
            orbital = np.sqrt(density) * np.exp(2j * np.pi * ks * (1 + erf(z)) / 2)
            derivative = orbital * (-z + 2j * np.pi * ks * density)
            return density, orbital, derivative

        def integrands(z):
            density, orb, der = values(z)
            gram = np.outer(orb.conj(), orb)
            # x,y factors are normalized Gaussian amplitudes. The sum of their
            # squared derivative norms is one.
            energies = (abs(der) ** 2 + abs(orb) ** 2) / 2
            return np.r_[gram.ravel(), energies, density**3]

        quadrature, _ = quad_vec(
            integrands, -np.inf, np.inf, epsabs=2e-13, epsrel=2e-13
        )
        gram = quadrature[: n * n].reshape(n, n)
        kin = quadrature[n * n : -1].real.sum()
        cube = quadrature[-1].real
        theory = 0.75 * n + (2 * np.pi) ** 2 * (ks @ ks) / (2 * np.pi * np.sqrt(3))
        bound = (1 + 4 * np.pi**2 * (n * n - 1) / 3) * 0.75 * n
        mass_err = 0.0
        for x, y, z in product([-0.7, 0.1, 1.3], repeat=3):
            _, orb, _ = values(z)
            val = (np.abs(orb) ** 2).sum() * np.exp(-x * x - y * y) / np.pi
            mass_err = max(
                mass_err, abs(val - n * np.exp(-x * x - y * y - z * z) / np.pi**1.5)
            )
        print(
            "Gaussian",
            n,
            "kin",
            kin,
            "bound",
            bound,
            "Gram",
            np.max(abs(gram - np.eye(n))),
            "density",
            mass_err,
            "kin identity err",
            abs(kin - theory),
            "cube err",
            abs(cube - 1 / (np.pi * np.sqrt(3))),
        )
        assert (
            max(
                abs(kin - theory),
                abs(cube - 1 / (np.pi * np.sqrt(3))),
                np.max(abs(gram - np.eye(n))),
                mass_err,
            )
            < 1e-11
            and kin <= bound
        )


def psd(matrix):
    return (
        matrix[0, 0] >= 0
        and matrix[1, 1] >= 0
        and sp.expand_complex(matrix.det()).simplify() >= 0
    )


def rounded_witness(m):
    one = sp.eye(2)
    lam = sp.Rational(1, 16)
    mesh = lam / (32 * m)
    center = one / 2
    spinors = [sp.Matrix([1, j + sp.I * (j + 2)]) for j in range(1, m + 1)]
    extreme = [(v * v.H) / v.dot(v.conjugate()) for v in spinors]
    extreme = [v.applyfunc(sp.simplify) for v in extreme]
    target = [(1 - lam) * v + lam * center for v in extreme]
    rounded = []

    def down(x):
        return mesh * sp.floor(x / mesh)

    for v in target:
        off = v[0, 1].expand(complex=True)
        c = down(sp.re(off)) + sp.I * down(sp.im(off))
        rounded.append(
            sp.Matrix([[down(v[0, 0]), c], [sp.conjugate(c), down(v[1, 1])]])
        )
    rounded[-1][1, 1] = m - sum(v.trace() for v in rounded) + rounded[-1][1, 1]
    assert sum(v.trace() for v in rounded) == m
    spectra = []
    for orig, want, hat in zip(extreme, target, rounded):
        reserve = (center + (hat - want) / lam).applyfunc(sp.simplify)
        assert psd(hat) and psd(one - hat)
        assert psd(reserve - one / 4) and psd(3 * one / 4 - reserve)
        assert ((1 - lam) * orig + lam * reserve - hat).applyfunc(
            sp.simplify
        ) == sp.zeros(2)
        spectra.extend(float(v) for v in reserve.eigenvals())
    # Evaluate the full Zeeman operator in an explicit determinant containing
    # one spinor on each site, using fermionic signs and exact complex integers.
    sector = Sector(m, m)
    psi = {}
    for spins in product([0, 1], repeat=m):
        mask = sum(1 << (2 * i + s) for i, s in enumerate(spins))
        psi[mask] = sp.prod(spinors[i][s] for i, s in enumerate(spins))
    norm = sum(sp.expand_complex(v * sp.conjugate(v)) for v in psi.values())
    fields = [
        sp.Matrix([[-i, -(i + 1) + 2 * sp.I], [-(i + 1) - 2 * sp.I, i]])
        for i in range(1, m + 1)
    ]
    paired = sum((field * dm).trace() for field, dm in zip(fields, extreme))
    many = 0
    for mask, amp in psi.items():
        for i, field in enumerate(fields):
            for a, b in product([0, 1], repeat=2):
                term = hopping(mask, 2 * i + b, 2 * i + a)
                if term:
                    dest, sign = term
                    many += sp.conjugate(psi.get(dest, 0)) * sign * amp * field[a, b]
    assert set(psi).issubset(sector.basis) and (many / norm - paired).simplify() == 0
    print(
        "witness",
        m,
        "mesh",
        mesh,
        "exact Zeeman",
        paired.simplify(),
        "reserve spectrum",
        min(spectra),
        max(spectra),
    )


def continuum_witness():
    coefficients = sp.Matrix([2, 1 + sp.I])
    numerator = (coefficients * coefficients.H).applyfunc(sp.expand_complex)
    denominator = numerator.trace()
    density = numerator / denominator
    assert denominator == 6 and density.trace() == 1 and density.rank() == 1
    assert density.eigenvals() == {sp.S.Zero: 1, sp.S.One: 1}
    print("continuum witness numerator", numerator, "common denominator", denominator)


if __name__ == "__main__":
    continuum_witness()
    gaussian()
    for m in (2, 4):
        rounded_witness(m)
