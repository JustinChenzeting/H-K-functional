"""Exact rational uniform-density obstruction for three electrons on L(K6)."""
from fractions import Fraction
from itertools import combinations
from math import isqrt

import numpy as np
from sympy import Matrix

from even_search import basis, graph, sector


def sqrt_floor(q, scale=10**10):
    return Fraction(isqrt(q.numerator*scale**2 // q.denominator), scale)


def certificate(u, iterations=30):
    edges = list(combinations(range(6), 2))
    incidence = np.array([[int(i in pair) for i in range(6)] for pair in edges])
    assert set(Matrix(incidence @ incidence.T - 2*np.eye(15, dtype=int)).eigenvals().items()) == {
        (8,1), (2,5), (-2,9)}
    orbitals = np.diff(incidence, axis=1)
    # Real unnormalized determinants: constant up/down core and a simple-root
    # valence orbital. Determinant ordering is up pair first, then down site.
    start = np.stack([orbitals[j]-orbitals[i] for i,j in combinations(range(15),2)])
    columns = np.repeat(start, 15, axis=0).astype(object)
    kinetic, doubles = sector(graph("L(K6)"),3)
    hopping = kinetic.tocoo()
    assert np.array_equal(hopping.data, hopping.data.astype(int))
    signs = hopping.data.astype(int)[:,None]
    interaction = (u*doubles.astype(int))[:,None]

    def apply_h(vectors):
        hv = interaction*vectors
        np.add.at(hv, hopping.row, signs*vectors[hopping.col])
        return hv

    for _ in range(iterations):
        columns = 14*columns - apply_h(columns)
    h_columns = apply_h(columns)
    gram = Matrix(columns.T @ columns)
    gram_inv = gram.inv()
    projected_h = Matrix(columns.T @ h_columns)
    projected_h2 = Matrix(h_columns.T @ h_columns)
    energy = projected_h[0,0]/gram[0,0]
    variance = projected_h2[0,0]/gram[0,0] - energy**2
    assert projected_h == energy*gram and projected_h2 == (variance+energy**2)*gram
    assert energy < -14 and gram.is_positive_definite
    leakage2 = Fraction(variance/(-14-energy)**2)

    occ_up, occ_dn = basis(15,2)[2].astype(int), basis(15,1)[2].astype(int)
    occ = (occ_up[:,None,:]+occ_dn[None,:,:]).reshape(-1,15)
    centered = []
    for i in (0,1,edges.index((2,3))):
        a = gram_inv*Matrix(columns.T @ (occ[:,i,None]*columns))
        assert a.trace() == 1
        centered.append(a-Matrix.eye(5)/5)
    # S6 symmetry gives only three entries of the 15 by 15 charge Gram
    # matrix: same edge, intersecting edges and disjoint edges.
    diagonal, adjacent, disjoint = [(centered[0]*a).trace() for a in centered]
    assert diagonal+8*adjacent+6*disjoint == 0
    eig_min = min(diagonal-disjoint+k*(adjacent-disjoint) for k in (2,-2))
    assert eig_min > 0
    trial_rms = sqrt_floor(Fraction(eig_min/20))
    leakage_upper = sqrt_floor(leakage2)+Fraction(1,10**10)
    density_lower = trial_rms-6*leakage_upper
    assert density_lower > 0
    result = density_lower**2
    print(f"U={u}  filter degree={iterations}  min-map-eigenvalue={float(eig_min):.10f}"
          f"  leakage<={float(leakage_upper):.10g}  squared residual>={float(result):.10f}")
    return result


if __name__ == "__main__":
    assert certificate(1) > Fraction(19859,10**7)
    assert certificate(4) > Fraction(17754,10**7)
