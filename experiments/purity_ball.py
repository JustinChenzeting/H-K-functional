"""Independent unit-ball open-shell checks and explicit Coulomb gap lower bound."""
from itertools import combinations_with_replacement
import mpmath as mp
import sympy as sp


def main():
    x,y,z,r = sp.symbols('x y z r',real=True)
    basis = [x*x-z*z, y*y-z*z, x*y, x*z, y*z]
    polys = [sp.Poly(a*b,x,y,z) for a,b in combinations_with_replacement(basis,2)]
    monomials = sorted(set.union(*(set(p.monoms()) for p in polys)))
    coeff = sp.Matrix([[p.coeff_monomial(m) for m in monomials] for p in polys])
    assert abs(coeff.det()) == 2
    u = r**3*(1-r)
    quotient=sp.integrate(u.diff(r)**2+6*(u/r)**2,(r,0,1))/(2*sp.integrate(u*u,(r,0,1)))
    assert quotient==18
    # Addition theorem plus the spherical convolution eigenvalues:
    # Integral of P_l(u.v)Y_L(v)dv = 4*pi/(2*l+1) delta_{lL} Y_L(u).
    p2 = sp.legendre(2,x)
    expansion=[(2*l+1)*sp.integrate(p2**2*sp.legendre(l,x),(x,-1,1))/2 for l in (0,2,4)]
    eigen=[25*c/(4*sp.pi*(2*l+1)) for l,c in zip((0,2,4),expansion)]
    assert eigen==[5/(4*sp.pi),5/(14*sp.pi),5/(14*sp.pi)]
    # w a real unit null vector for the pure shell matrix. 0<=b<=1 for
    # b=(w.Y)^2/(5/(4pi)); its expectation differs by 2/35 from the ensemble.
    moment = eigen[1]/eigen[0]/5
    assert moment==sp.Rational(2,35)
    loss=(moment/9)**2
    # e(2)-e(1)>=2, e(3)-e(2)>=3, second radial levels >=2*pi^2.
    # Since e(2)<=18 and pi>25/8, every excitation costs >3/2.
    assert 2*sp.Rational(25,8)**2-18 > sp.Rational(3,2)
    g=sp.Rational(3,2)*loss
    assert g==sp.Rational(2,33075)
    gamma=10**7
    lower=gamma**2*g-gamma*432
    assert lower>17*10**8
    print('quartic determinant (absolute)',abs(coeff.det()),'radial Rayleigh quotient',quotient)
    print('angular convolution eigenvalues',eigen,'moment gap',moment,'kinetic gap >=',g)
    print('gamma',gamma,'Coulomb gap >=',lower,';',lower.evalf(25))

    mp.mp.dps=65
    e=[mp.besseljzero(mp.mpf(l)+mp.mpf('.5'),1)**2/2 for l in range(4)]
    many=2*e[0]+6*e[1]+e[2]
    excitation=min(e[2]-e[1],e[3]-e[2],2*mp.pi**2-e[2])
    assert abs(e[0]-mp.pi**2/2)<mp.mpf('1e-58')
    for l,el in enumerate(e):
        assert abs(mp.besselj(mp.mpf(l)+mp.mpf('.5'),mp.sqrt(2*el)))<mp.mpf('1e-58')
    print('Dirichlet shell energies',*(mp.nstr(el,16) for el in e))
    print('nine-particle ground, excitation gap',mp.nstr(many,17),mp.nstr(excitation,17))


if __name__=='__main__':
    main()
