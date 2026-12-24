"""Reduced van der Waals isotherms. Used by content/thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/van-der-waals-isotherms.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

v = np.linspace(0.42, 5, 600)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
for Tr, col in [(0.85, BLUE), (0.95, GREEN), (1.0, INK), (1.1, RED)]:
    ax.plot(v, 8 * Tr / (3 * v - 1) - 3 / v**2, color=col, label=f"$T/T_c = {Tr}$")
ax.plot(1, 1, "o", color=INK)
ax.annotate("critical point", xy=(1.03, 0.97), xytext=(1.5, 0.22), arrowprops=dict(arrowstyle="-", color=INK, lw=0.6))
ax.set(xlabel="$v / v_c$", ylabel="$p / p_c$", xlim=(0.4, 5), ylim=(0, 2))
ax.legend()
save(fig)
