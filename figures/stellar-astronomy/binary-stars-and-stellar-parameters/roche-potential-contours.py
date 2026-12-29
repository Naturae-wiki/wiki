"""Equipotentials of the Roche potential in the orbital plane for a mass ratio M2/M1 = 0.5.

The thick line is the critical surface through the inner Lagrange point L1, which outlines the
two Roche lobes; L1, L2 and L3 are found numerically. Distances are in units of the separation.
Used by stellar-astronomy/binary-stars-and-stellar-parameters/close-binaries-and-roche-lobes.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
from scipy.optimize import brentq

plt.rcParams["svg.fonttype"] = "none"
q = 0.5
m1, m2 = 1 / (1 + q), q / (1 + q)          # star 1 at x = 0, star 2 at x = 1, G(M1+M2) = a = 1


def phi(x, y):
    return -m1 / np.hypot(x, y) - m2 / np.hypot(x - 1, y) - 0.5 * ((x - m2) ** 2 + y ** 2)


dphi = lambda x: (phi(x + 1e-7, 0.0) - phi(x - 1e-7, 0.0)) / 2e-7
L = {"L1": brentq(dphi, 0.05, 0.95), "L2": brentq(dphi, 1.05, 2.0), "L3": brentq(dphi, -2.0, -0.05)}
x, y = np.meshgrid(np.linspace(-1.5, 2.0, 76), np.linspace(-1.2, 1.2, 52))
P = phi(x, y)
fig, ax = plt.subplots(figsize=(7.5, 5.2))
crit = phi(L["L1"], 0.0)
for lev in [crit - 0.25, phi(L["L2"], 0.0), phi(L["L3"], 0.0)]:
    ax.contour(x, y, P, levels=[lev], colors=BLUE, linewidths=0.9, linestyles="solid")
ax.contour(x, y, P, levels=[crit], colors=INK, linewidths=2.4, linestyles="solid")
for name, xl in L.items():
    ax.plot(xl, 0, "x", color=RED, ms=8, mew=2)
    ax.text(xl, -0.13, name, ha="center", va="top", fontsize=12, color=RED)
ax.plot([0, 1], [0, 0], "o", color=INK, ms=5)
ax.text(0, 0.07, "M1", ha="center", fontsize=12)
ax.text(1, 0.07, "M2", ha="center", fontsize=12)
ax.plot(m2, 0, "+", color=INK, ms=8)
ax.text(m2, 0.62, "Roche lobes (thick)", ha="center", fontsize=12)
ax.set_xlabel("x / a")
ax.set_ylabel("y / a")
ax.set_xticks([-1, 0, 1, 2])
ax.set_yticks([-1, 0, 1])
ax.set_aspect("equal")
fig.tight_layout()
save(fig)
