"""Make the phase-4 figure and print the measured mesh-refinement rates."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import NullFormatter
import numpy as np
from scipy.optimize import curve_fit


def coincidence_figure(folder):
    data = np.genfromtxt(folder / "coincidence_box.csv", delimiter=",", names=True)
    nodes = data["L"]
    penalty = data["c_minus_b"]
    exchange = data["f_minus_b"]

    def inverse_log(m, amplitude, shift):
        return amplitude / (np.log(m + 1) + shift)

    fitted, _ = curve_fit(inverse_log, nodes, penalty, p0=[0.7, 1.0])
    for sel in (slice(None), nodes >= 16):
        m = nodes[sel]
        ab, _ = curve_fit(inverse_log, m, penalty[sel], p0=fitted)
        rmse = np.sqrt(np.mean((inverse_log(m, *ab) - penalty[sel])**2))
        slope, limit = np.polyfit((m+1)**-2, exchange[sel], 1)
        print(f"L={int(m[0])}..{int(m[-1])}  coincidence A={ab[0]:.6f} "
              f"B={ab[1]:.6f}  RMS={rmse:.3g}  exchange limit={limit:.6f} "
              f"coefficient={slope:.6f}")

    fig, (cost, log_fit) = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained")
    cost.plot(nodes, exchange, "o-", color="#256387", label="Fermionic exchange")
    cost.plot(nodes, penalty, "s-", color="#9a4a22", label="Exclude coincidence")
    cost.set(title="Cost at fixed density", xlabel="Interior sites per axis",
             ylabel="Energy above bosonic value (hartree)", xticks=[8, 12, 16, 20, 24],
             ylim=(0, 0.55))
    cost.legend(frameon=False, fontsize=9, loc="center right")
    xs = np.linspace(8, 24, 150)
    log_fit.plot(np.log(xs+1), 1/inverse_log(xs, *fitted), color="#9a4a22",
                 label="Inverse-log fit")
    log_fit.plot(np.log(nodes+1), 1/penalty, "s", color="#9a4a22",
                 markerfacecolor="white", label="Grid values")
    log_fit.set(title="Logarithmic refinement", xlabel=r"$\ln(L+1)$",
                ylabel=r"Inverse coincidence penalty (hartree$^{-1}$)")
    log_fit.legend(frameon=False, fontsize=9)
    for axis in (cost, log_fit):
        axis.spines[["top", "right"]].set_visible(False)
    return fig


def main():
    folder = Path(__file__).resolve().parent
    with (folder / "three_electrons.csv").open() as source:
        rows = [r for r in csv.DictReader(source) if r["stencil"] == "mixed"]
    fig, (rates, gaps) = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained")
    gammas = [1, 2, 4]
    colors = ["#256387", "#9a4a22", "#42754c"]
    finest_gaps = []
    for gamma, color in zip(gammas, colors):
        data = sorted((r for r in rows if int(r["gamma"]) == gamma),
                      key=lambda r: int(r["nodes"]))
        h = np.array([float(r["h"]) for r in data])
        error = np.array([float(r["f_dual_minus_fisher_q"]) for r in data])
        rates.loglog(h, error, "o-", color=color, label=rf"$\gamma={gamma}$")
        slope = np.polyfit(np.log(h[-3:]), np.log(error[-3:]), 1)[0]
        print(f"gamma={gamma}  fine-three slope={slope:.4f}  "
              f"last-pair slope={np.log(error[-1]/error[-2])/np.log(h[-1]/h[-2]):.4f}")
        finest_gaps.append(float(data[-1]["gap_lower"]))
    ref = np.array([0.0375, 0.1])
    rates.loglog(ref, ref * 0.36, "--", color="0.45", linewidth=1, label=r"$\propto h$")
    rates.set(xlabel="Grid spacing $h$ (bohr)", ylabel=r"$F_{\rm F}-\mathcal{E}[Q]$ (hartree)",
              title="Reconstructed probability")
    ticks = [0.04, 0.08, 0.16, 0.32, 0.5]
    rates.set_xticks(ticks, labels=[str(tick) for tick in ticks])
    rates.xaxis.set_minor_formatter(NullFormatter())
    rates.legend(frameon=False, fontsize=8, ncols=2)
    gaps.plot(gammas, finest_gaps, "o-", color="#253f53")
    gaps.set(xlabel=r"Compression $\gamma$", ylabel=r"$F_{\rm F}-F_{\rm B}$ (hartree)",
             title="Exchange cost at 31 grid sites", xticks=gammas, ylim=(0, 13))
    for g, gap in zip(gammas, finest_gaps):
        gaps.annotate(f"{gap:.3f}", (g, gap), xytext=(0, 8), textcoords="offset points",
                      ha="center", fontsize=9)
    for axis in (rates, gaps):
        axis.spines[["top", "right"]].set_visible(False)
    coincidence = coincidence_figure(folder)
    with PdfPages(folder / "transport.pdf") as pdf:
        for page in (fig, coincidence):
            pdf.savefig(page, bbox_inches="tight")
            plt.close(page)


if __name__ == "__main__":
    main()
