import sympy as sp
from sympy.polys.numberfields.galoisgroups import galois_group
F,U,t,d=sp.symbols('F U t d')
P=(F**6 - 2*F**5*U + F**4*(-2*U**2*d**2 + U**2 + 12*d**2*t**2 - 4*t**2) + F**3*(4*U**3*d**2 - 52*U*d**2*t**2 + 4*U*t**2) + F**2*(U**4*d**4 - 2*U**4*d**2 + 20*U**2*d**4*t**2 + 76*U**2*d**2*t**2 + 48*d**4*t**4 - 32*d**2*t**4) + F*(-2*U**5*d**4 - 44*U**3*d**4*t**2 - 36*U**3*d**2*t**2 - 176*U*d**4*t**4 + 144*U*d**2*t**4) + U**6*d**4 + 24*U**4*d**4*t**2 + 4*U**2*d**6*t**4 + 120*U**2*d**4*t**4 - 108*U**2*d**2*t**4 + 64*d**6*t**6 - 64*d**4*t**6)
print('U=0:',sp.factor(P.subs(U,0)))
for (Uv,dv) in [(1,sp.Rational(1,3)),(3,sp.Rational(1,2)),(2,sp.Rational(2,5)),(5,sp.Rational(1,7)),(sp.Rational(7,3),sp.Rational(3,11))]:
    Q=sp.Poly(P.subs({U:Uv,t:1,d:dv}),F)
    fl=sp.factor_list(Q.as_expr())
    print('U=',Uv,'d=',dv,'factors degs:',[sp.degree(f,F) for f,_ in fl[1]])
    if len(fl[1])==1 and sp.degree(fl[1][0][0],F)==6:
        G,alt=galois_group(sp.Poly(fl[1][0][0],F),by_name=True)
        print('   Galois group:',G)
