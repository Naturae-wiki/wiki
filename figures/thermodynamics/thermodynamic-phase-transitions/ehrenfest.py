"""First- vs second-order transitions: G, S and C_p. Used by content/thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/ehrenfest.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0, 2, 400)
fig, axs = plt.subplots(2, 3, figsize=(8, 4), sharex=True)
G1 = np.where(T < 1, -0.2 * T - 0.15 * T**2, -0.35 - 1.2 * (T - 1) - 0.15 * (T - 1) ** 2)
S1 = np.where(T < 1, 0.2 + 0.3 * T, 0.9 + 0.3 * T)
C1 = np.where(np.abs(T - 1) < 0.01, 3, 0.3 * T)
G2 = np.where(T < 1, -0.5 * T - 0.2 * T**2, -0.7 - 0.9 * (T - 1) - 0.05 * (T - 1) ** 2)
S2 = -np.gradient(G2, T)
C2 = np.where(T < 1, 0.4 * T, 0.1 * T)  # T dS/dT
for row, (G, S, C) in enumerate([(G1, S1, C1), (G2, S2, C2)]):
    for col, (y, lab) in enumerate([(G, "$G$"), (S, "$S$"), (C, "$C_p$")]):
        ax = axs[row, col]
        ax.plot(T, y, color=[RED, BLUE][row])
        ax.axvline(1, color=INK, lw=0.5, ls=":")
        ax.set(yticks=[], xticks=[1], xticklabels=["$T_t$"])
        if row == 0:
            ax.set_title(lab)
axs[0, 0].set_ylabel("first order")
axs[1, 0].set_ylabel("second order")
save(fig)
