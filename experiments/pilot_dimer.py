"""Dimer pilot. Can exact arithmetic resolve the Galois witnesses and the physical root?"""

from pathlib import Path
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning


def main():
    f, u, t, d, y = sp.symbols("F U t d y")
    design = Path(__file__).resolve().parents[1] / "design" / "dimer_sextic.txt"
    formula = next(line[4:] for line in design.read_text().splitlines() if line.startswith("P = "))
    sextic = sp.sympify(formula, locals={"F": f, "U": u, "t": t, "d": d})
    print("Balanced density:", sp.factor(sextic.subs(d, 0)))
    specialized = sextic.subs({u: 1, t: 1, d: sp.Rational(1, 3)})
    x = sp.symbols("x")
    e = f+x/3
    q = sp.expand(e*((e-1)**2-x**2)-4*(e-1))
    print("Res(q,q')/P, det(E-H), pilot specialization:",
          sp.cancel(sp.resultant(q, sp.diff(q, x), x) / specialized))
    poly = sp.Poly(3**6 * specialized.subs(f, y/3), y, domain=sp.ZZ)
    disc = poly.discriminant()
    print("Monic in y=3F:", poly.as_expr())
    print("Discriminant:", sp.factorint(disc))
    wanted = {(6,), (1, 5), (1, 1, 1, 1, 2)}
    for p in sp.primerange(2, 2000):
        if disc % p == 0:
            continue
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SymPyDeprecationWarning)
            _, factors = poly.set_modulus(p).factor_list()
        pattern = tuple(sorted(g.degree() for g, m in factors for _ in range(m)))
        if pattern in wanted:
            print("p =", p, "degrees", pattern, "factors", [g.as_expr() for g, _ in factors])
            wanted.remove(pattern)
        if not wanted:
            break
    if wanted:
        raise ArithmeticError(f"Missing Frobenius witnesses for {wanted}")
    print("Real roots F (50 significant digits displayed, rational widths <= 1e-55):")
    for (lo, hi), multiplicity in poly.intervals(eps=sp.Rational(1, 10**55)):
        print(sp.N((lo+hi)/6, 50), "multiplicity", multiplicity)


if __name__ == "__main__":
    main()
