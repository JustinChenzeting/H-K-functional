"""Independent density-constrained Fisher primals and all-spin Fock dual."""
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, spsolve

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fock import Sector

LENGTH = 4.0


class ProbabilitySearch:
    def __init__(self, m, ordered):
        self.m = m
        h = LENGTH / (m + 1)
        self.t = 1 / (2*h*h)
        points = [p for p in product(range(m), repeat=3) if not ordered or p[0] < p[1]]
        self.points = np.array(points)
        idx = {p: i for i, p in enumerate(points)}
        edges = []
        for i, p in enumerate(points):
            for axis in range(3):
                q = list(p)
                q[axis] += 1
                if tuple(q) in idx:
                    edges.append((i, idx[tuple(q)]))
        self.left, self.right = np.array(edges).T
        a = sparse.csr_matrix((np.ones(len(edges)), (self.left, self.right)),
                              shape=(len(points), len(points)))
        self.adj = a + a.T
        self.boundary = 6 - np.asarray(self.adj.sum(axis=1)).ravel()
        self.occ = sparse.csr_matrix((np.ones(3*len(points)),
                                      (self.points.ravel(), np.repeat(np.arange(len(points)), 3))),
                                     shape=(m, len(points)))
        i,j,k = self.points.T
        self.w = sum(1/np.sqrt(1 + (h*(a-b))**2) for a,b in ((i,j),(i,k),(j,k)))

    def energy(self, q):
        s = np.sqrt(q)
        diffs = s[self.left] - s[self.right]
        return self.t*(diffs @ diffs + self.boundary @ q) + self.w @ q

    def solve(self, target, q):
        """Equality-constrained Newton steps in masses, scaled by sqrt(q)."""
        assert q.min() > 0 and np.max(abs(self.occ @ q - target)) < 1e-12
        for it in range(80):
            s = np.sqrt(q)
            ratio = (self.adj @ s)/s
            gradient = self.w + self.t*(6-ratio)
            constraints = self.occ.multiply(s).tocsr()
            hessian = (self.t/2)*(sparse.diags(ratio) - self.adj)
            system = sparse.bmat([[hessian, constraints.T],[constraints, None]], format="csc")
            step = spsolve(system, np.r_[-s*gradient, target-self.occ@q])
            dq = s*step[:len(q)]
            v = step[len(q):]
            reduced = gradient + self.occ.T @ v
            energy = self.energy(q)
            # Convex homogeneity: J(p) >= grad J(q).p for all p. Adding
            # v.A(p) and minimizing over normalized masses gives a lower bound.
            lower = reduced.min() - v @ target
            if abs(energy-lower) < 2e-12:
                return energy, lower, np.max(abs(self.occ@q-target)), it
            negative = dq < 0
            alpha = min(1.0, 0.98*np.min(-q[negative]/dq[negative], initial=np.inf))
            while self.energy(q+alpha*dq) > energy + 1e-4*alpha*(gradient@dq) + 2e-15*abs(energy):
                alpha *= 0.5
                if alpha < 1e-13:
                    raise ArithmeticError("Newton line search stalled")
            q = q+alpha*dq
        raise ArithmeticError(("Fisher solve failed", energy-lower))


class FockDual:
    def __init__(self,m):
        fock = Sector(m,3)
        h = LENGTH / (m+1)
        x = h*np.arange(m)
        pair = 1/np.sqrt(1+(x[:,None]-x)**2)
        interaction = ((fock.occ@pair*fock.occ).sum(axis=1)-3)/2
        H = sparse.csr_matrix(fock.T)/(2*h*h) + sparse.diags(3/h**2+interaction)
        self.blocks = []
        spin_up_mask = sum(1<<(2*i) for i in range(m))
        spins = np.array([(b & spin_up_mask).bit_count() for b in fock.basis])
        for up in range(4):
            ix = np.flatnonzero(spins==up)
            self.blocks.append((H[ix,:][:,ix], fock.occ[ix]))
        mode = np.arange(1,m)
        self.basis = np.cos(np.pi*np.outer(np.arange(m)+0.5,mode)/m)*mode

    def solve(self, target):
        rng = np.random.default_rng(3007)
        starts = [rng.normal(size=ham.shape[0]) for ham, _ in self.blocks]

        def evaluate(theta, fresh=False):
            v = self.basis@theta
            ground = []
            for i,(ham,occ) in enumerate(self.blocks):
                H = ham+sparse.diags(occ@v)
                start = rng.normal(size=ham.shape[0]) if fresh else starts[i]
                e,u = eigsh(H,k=1,which="SA",v0=start,tol=1e-13)
                starts[i] = u[:,0]
                ground.append((e[0], starts[i]**2@occ))
            e,density = min(ground,key=lambda z:z[0])
            return v@target-e, (target-density)@self.basis, max(abs(target-density))

        def objective(theta):
            return evaluate(theta)[:2]

        fit = minimize(objective, np.zeros(len(target)-1), jac=True, method="BFGS",
                       options={"gtol":2e-11,"maxiter":100})
        theta = fit.x
        _, grad, error = evaluate(theta)
        if error > 1e-11:
            steps = 1e-5*np.eye(len(theta))
            response = np.column_stack([(evaluate(theta+d)[1]-grad)/1e-5 for d in steps])
            theta = theta - np.linalg.solve(response,grad)
        negdual, _, error = evaluate(theta, fresh=True)
        if error > 2e-10:
            raise ArithmeticError(("Fock density error",error))
        return -negdual, error


def compare(m):
    chamber, free = ProbabilitySearch(m,True), ProbabilitySearch(m,False)
    dual = FockDual(m)
    phi = np.sqrt(2/(m+1))*np.sin(np.pi*np.outer(np.arange(1,m+1),[1,2,3])/(m+1))
    first,second,third = phi.T
    i,j,k = chamber.points.T
    det = first[i]*second[j] - first[j]*second[i]
    shapes = {"box":first, "tilted":(first+0.35*second)/np.sqrt(1+0.35**2),
              "two-lobed":(first+0.65*third)/np.sqrt(1+0.65**2)}
    for name, down in shapes.items():
        target = first**2+second**2+down**2
        primal, plower, pres, steps = chamber.solve(target,(det*down[k])**2)
        boson, blower, bres, bsteps = free.solve(target,np.prod((target/3)[free.points],axis=1))
        fock, fres = dual.solve(target)
        if abs(primal-fock) > 2e-11 or max(pres,bres)>1e-12 or fock<=boson:
            raise ArithmeticError((name,primal,fock,boson))
        yield dict(shape=name, sites=m,h=LENGTH/(m+1),F_fock_dual=fock,F_chamber=primal,
                   primal_minus_dual=primal-fock,B_unconstrained=boson,exchange_gap=fock-boson,
                   fock_density_error=fres,chamber_density_error=pres,boson_density_error=bres,
                   chamber_lower=plower,boson_lower=blower,chamber_steps=steps,boson_steps=bsteps)


if __name__=="__main__":
    with Path(__file__).with_suffix(".csv").open("w",newline="") as out:
        writer=None
        for m in (7,11):
            for row in compare(m):
                if writer is None:
                    writer=csv.DictWriter(out,fieldnames=row)
                    writer.writeheader()
                writer.writerow(row)
                out.flush()
                print(row["shape"],m,row["primal_minus_dual"],row["exchange_gap"],flush=True)
