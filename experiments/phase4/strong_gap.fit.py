"""Tail-model comparison and the mesh-refinement figure."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares

root = Path(__file__).resolve().parent
data = np.genfromtxt(root/"strong_gap.csv",names=True,delimiter=",")
models = {
    "plateau": (lambda p,x: p[0]+p[1]/np.sqrt(x), [0.001,0.5], [0,0]),
    "sqrt_growth": (lambda p,x: p[0]+p[1]*np.sqrt(x), [0.02,0.001], [-np.inf,0]),
    "exponential": (lambda p,x: p[0]*np.exp(-p[1]*np.sqrt(x)), [2,0.4], [0,0]),
    "inverse_power": (lambda p,x: p[0]*(x/64)**(-p[1]), [0.05,2], [0,0]),
}
fig, axes = plt.subplots(1,2,figsize=(8.1,3.3),layout="constrained")
with (root/"strong_gap.fits.csv").open("w",newline="") as out:
    writer=csv.writer(out)
    writer.writerow(("mesh","model","parameter_1","parameter_2","fit_RMSE","heldout_RMSE"))
    for m,color in ((6,"#336787"),(8,"#a24b24")):
        rows=data[data["mesh"]==m]
        x,y=rows["coupling"],rows["gap"]
        training=(x>=64)&(x<=400)
        held=x>400
        for name,(model,initial,lower) in models.items():
            fit=least_squares(lambda p:model(p,x[training])-y[training],initial,
                              bounds=(lower,[np.inf,np.inf]),ftol=1e-14,xtol=1e-14,gtol=1e-14)
            rmse=lambda values: np.sqrt(np.mean(values**2))
            record=(m,name,*fit.x,rmse(fit.fun),rmse(model(fit.x,x[held])-y[held]))
            writer.writerow(record)
            print(*record)
        axes[0].loglog(x,y,"o-",color=color,label=f"{m} × {m}",markersize=4)
        axes[1].semilogx(x,rows["C3_H_B"],"o-",color=color,label=f"{m} × {m}",markersize=4)
for ax in axes:
    ax.set_xlabel(r"Interaction strength $\lambda$")
    ax.spines[["top","right"]].set_visible(False)
    ax.legend(frameon=False)
axes[0].set_ylabel("Fermion − boson (hartree)")
axes[1].set_ylabel(r"$(2/3)\,H(P_{\rm B})$ (hartree)")
fig.savefig(root/"strong_gap.pdf",bbox_inches="tight")
