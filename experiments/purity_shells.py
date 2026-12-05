"""Dirichlet unit ball: level order, particle numbers with one electron or hole in an l>=2 shell,
and linear independence of products of real degree-l harmonics (exact rank), l=2..6."""
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
cutoff = 22
levels = []
# Radial min-max on the unit interval gives z² >= (k*pi)² + l(l+1).
l = 0
while mp.pi**2 + l*(l+1) < cutoff**2:
    k = 1
    while (k*mp.pi)**2 + l*(l+1) < cutoff**2:
        z = mp.besseljzero(l + mp.mpf(1)/2, k)
        if z >= cutoff:
            break
        levels.append((z, l, k))
        k += 1
    l += 1
levels.sort()
gaps = min(levels[i+1][0] - levels[i][0] for i in range(len(levels)-1))
M, Ns = 0, []
for z, l, k in levels:
    if l >= 2: Ns += [M + 1, M + 2*(2*l+1) - 1]
    M += 2*(2*l+1)
print('first levels', [(f'{float(z):.4f}', l, k) for z, l, k in levels[:12]])
print(f'min gap between distinct levels below {cutoff}:', mp.nstr(gaps, 6))
print('N with one electron/hole in an l>=2 shell:', sorted(set(Ns))[:16])
x, y, zz = sp.symbols('x y z')
for l in range(2, 7):
    # real basis of degree-l harmonics: harmonic projections of all degree-l monomials, then a basis
    mons = sp.itermonomials([x, y, zz], l, l)
    # basis of harmonic polynomials = kernel of Laplacian on degree-l polys
    monl = sorted(mons, key=str)
    cs = sp.symbols(f'c0:{len(monl)}')
    P = sum(c*m for c, m in zip(cs, monl))
    lapP = sp.Poly(sp.expand(sp.diff(P, x, 2) + sp.diff(P, y, 2) + sp.diff(P, zz, 2)), x, y, zz)
    eqs = lapP.coeffs()
    A = sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs])
    ker = A.nullspace()
    H = [sp.expand(sum(v[i]*monl[i] for i in range(len(monl)))) for v in ker]
    assert len(H) == 2*l + 1
    prods = [sp.Poly(sp.expand(H[a]*H[b]), x, y, zz) for a in range(len(H)) for b in range(a, len(H))]
    allm = sorted(set().union(*[p.monoms() for p in prods]))
    R = sp.Matrix([[p.coeff_monomial(m) for m in allm] for p in prods]).rank()
    assert R == len(prods), f'dependent harmonic products at l={l}: rank {R} of {len(prods)}'
    print(f'l={l}: harmonics {len(H)}, products {len(prods)}, rank {R}, independent {R == len(prods)}')
