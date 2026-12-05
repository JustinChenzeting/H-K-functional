"""Exact elimination, specialized Galois certificate and discriminant loci."""

import csv
import random
import warnings
from collections import Counter
from pathlib import Path

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning

OUT = Path(__file__).resolve().parent
F, U, t, d, E, x, y, z = sp.symbols("F U t d E x y z")
design_line = next(
    line
    for line in (OUT.parent / "design/dimer_sextic.txt").read_text().splitlines()
    if line.startswith("P = ")
)
P = sp.sympify(design_line[4:])
B = E * (E - U) ** 2 - 4 * t**2 * (E - U)
A = sp.expand(E * sp.diff(B, E) - B)
q = sp.Poly((-B + E * x**2).subs(E, F + d * x), x)


def verify_identities():
    coupling = -sp.sqrt(2) * t
    hamiltonian = sp.Matrix(
        [[U + x, 0, coupling], [0, U - x, coupling], [coupling, coupling, 0]]
    )
    assert sp.expand((hamiltonian - E * sp.eye(3)).det() + B - E * x**2) == 0
    # On the spectral curve x²=B/E, differentiate this relation to eliminate x.
    resultant = sp.resultant((F - E) * A + 2 * E * B, d**2 * A**2 - 4 * E**3 * B, E)
    assert sp.expand(resultant - 2**18 * U**4 * t**12 * (U**2 + 16 * t**2) * P) == 0
    assert sp.expand(q.discriminant() - 4 * P) == 0
    assert sp.expand(q.resultant(q.diff()) + 4 * d * (1 - d**2) * P) == 0
    assert sp.Poly(P, F, U, t, d, domain=sp.QQ).is_irreducible
    assert sp.Poly(P, F, domain=sp.QQ.frac_field(U, t, d)).is_irreducible
    point = {F: 1, U: 1, t: 1, d: 0}
    assert P.subs(point) == 0 and sp.diff(P, F).subs(point) == -4
    assert sp.expand(P.subs(d, 0) - F**3 * (F - U) * (F**2 - U * F - 4 * t**2)) == 0
    assert (
        sp.expand(
            P.subs(U, 0)
            - (F**2 + 4 * d**2 * t**2) ** 2 * (F**2 - 4 * t**2 * (1 - d**2))
        )
        == 0
    )
    disc = sp.factor(sp.discriminant(P.subs(t, 1), F))
    quartic = next(f for f, m in sp.factor_list(disc)[1] if m == 3).subs(d**2, z)
    assert (
        sp.expand(
            disc
            - 2**16
            * U**2
            * d**4
            * (U**2 + 16)
            * (1 - d**2)
            * quartic.subs(z, d**2) ** 3
        )
        == 0
    )
    print("Q(u,z) =", sp.collect(quartic, z))
    print("Disc_z Q =", sp.factor(sp.discriminant(quartic, z)))
    print("Q(u,0), Q(u,1) =", quartic.subs(z, 0), sp.expand(quartic.subs(z, 1)))
    normalized = P.subs(t, 1).subs(d**2, z)
    assert (
        sp.expand(
            t**6 * normalized.subs({U: U / t, F: F / t, z: d**2}, simultaneous=True) - P
        )
        == 0
    )
    sub1 = sp.Poly(sp.subresultants(normalized, sp.diff(normalized, F), F)[-2], F).LC()
    noncollision = sp.factor(sp.resultant(quartic, sub1, z))
    positive = (
        U**22
        * (U**2 + 16) ** 5
        * (2 * U**2 + 27) ** 3
        * (U**6 + 8 * U**4 + 11 * U**2 + 27) ** 6
    )
    assert sp.cancel(noncollision / positive).is_positive
    print("Resultant with leading degree-one subresultant =", noncollision)
    for density, expected in [(sp.Rational(1, 10), 4), (sp.Rational(1, 3), 2)]:
        fiber = sp.Poly(normalized.subs({U: 1, z: density**2}), F)
        assert fiber.count_roots(-sp.oo, sp.oo) == expected
    print("Endpoint:", sp.factor(P.subs(d, 1)))
    return quartic


def power_mod(base, exponent, modulus):
    result = base**0
    while exponent:
        if exponent % 2:
            result = (result * base).rem(modulus)
        base = (base * base).rem(modulus)
        exponent //= 2
    return result


def certificate():
    poly = sp.Poly(
        3**6 * P.subs({U: 1, t: 1, d: sp.Rational(1, 3), F: y / 3}), y, domain=sp.ZZ
    )
    disc = poly.discriminant()
    group, alternate = poly.galois_group(by_name=True)
    assert group.name == "S6" and not alternate
    reference_remainders = {
        (5, 2): y**5 + y**4 + y**3 - y**2 - 2 * y - 1,
        (5, 3): -2 * y**5 - 2 * y**4 + y**2 - 2 * y + 1,
        (19, 1): 3 * y**4 + 8 * y**3 + 9 * y**2 + 2 * y - 8,
        (271, 1): -y - 14,
    }
    lines = [
        "Exact arithmetic, tolerance zero. Run .venv/bin/python experiments/dimer_algebra.py",
        "U=t=1, d=1/3. y=3F. Q(y)=3^6 P(y/3) = " + str(poly.as_expr()),
        f"disc(Q) = {disc} = {sp.factorint(disc)} (prime: exponent), nonsquare.",
    ]
    for p, pattern in [(5, [6]), (19, [1, 5]), (271, [1, 1, 1, 1, 2])]:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SymPyDeprecationWarning)
            _, factors = poly.set_modulus(p).factor_list()
        assert (
            disc % p
            and sorted(g.degree() for g, m in factors for _ in range(m)) == pattern
        )
        lines.append(
            f"p={p} degrees={pattern}: "
            + " * ".join(f"({g.as_expr()})" for g, m in factors)
        )
        # Rabin criterion, independently check each factor using powers of Frobenius.
        for g, m in factors:
            Y = sp.Poly(y, y, modulus=p)
            n = g.degree()
            assert (power_mod(Y, p**n, g) - Y).rem(g).is_zero
            for ell in sp.factorint(n):
                j = n // ell
                remainder = power_mod(Y, p**j, g)
                assert remainder == sp.Poly(reference_remainders[p, j], y, modulus=p)
                assert (remainder - Y).gcd(g).degree() == 0
                lines.append(
                    f"  j={j}: y^(p^j) mod factor = {remainder.as_expr()}, gcd(r_j-y,g)=1"
                )
    lines += [
        "Mod 5 proves transitivity. Degrees mod 19 and 271 give a 5-cycle and a transposition.",
        "A 5-cycle preserves no nontrivial block partition in degree 6. The conjugates of",
        "a transposition in a primitive group form a connected graph and hence generate S6.",
        "SymPy exact splitting-field group = " + str(group),
    ]
    (OUT / "galois_certificate.txt").write_text("\n".join(lines) + "\n")


def survey():
    rng = random.Random(20261204)
    rows = {}
    while len(rows) < 64:
        den = rng.randint(2, 29)
        uv = sp.Rational(rng.randint(1, 40), rng.randint(1, 12))
        dv = sp.Rational(rng.choice([-1, 1]) * rng.randint(1, den - 1), den)
        if (uv, dv) in rows:
            continue
        p = sp.Poly(P.subs({U: uv, t: 1, d: dv}), F, domain=sp.QQ)
        factors = p.factor_list()[1]
        degrees = [f.degree() for f, m in factors for _ in range(m)]
        group = p.galois_group(by_name=True)[0].name if degrees == [6] else "reducible"
        rows[uv, dv] = (str(uv), str(dv), str(degrees), group)
    with (OUT / "galois_survey.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(["U", "d", "factor_degrees", "group"])
        writer.writerows(rows.values())
    print("survey", Counter(row[-1] for row in rows.values()))
    print("exceptions", [row for row in rows.values() if row[-1] != "S6"])


if __name__ == "__main__":
    verify_identities()
    certificate()
    survey()
