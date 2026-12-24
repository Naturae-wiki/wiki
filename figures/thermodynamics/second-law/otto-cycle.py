"""Otto cycle on the p-V diagram. Used by content/thermodynamics/second-law/otto-cycle.md.

Run: python figures/thermodynamics/second-law/otto-cycle.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, r = 1.4, 6.0
V1, V2 = r, 1.0
p1 = 1.0
p2 = p1 * r**g
p3 = 2.5 * p2
p4 = p3 / r**g
fig, ax = plt.subplots(figsize=(5.5, 3.6))
v = np.linspace(V2, V1, 100)
ax.plot(v, p1 * (V1 / v) ** g, color=INK)
ax.plot(v, p4 * (V1 / v) ** g, color=INK)
ax.plot([V2, V2], [p2, p3], color=RED, lw=2.5)
ax.plot([V1, V1], [p1, p4], color=BLUE, lw=2.5)
ax.text(V2 + 0.95, 0.72 * p3, "$Q_h$ (combustion)", color=RED)
ax.annotate("", xy=(V2 + 0.04, 0.74 * p3), xytext=(V2 + 0.9, 0.74 * p3), arrowprops=dict(arrowstyle="->", color=RED))
ax.text(V1 - 1.4, p4 + 3, "$Q_c$ (exhaust)", color=BLUE)
for n, x, y, ha, va in (("1", V1, p1, "left", "center"), ("2", V2, p2, "right", "center"),
                        ("3", V2, p3, "right", "center"), ("4", V1, p4, "left", "center")):
    ax.text(x + (0.08 if ha == "left" else -0.08), y, n, ha=ha, va=va)
ax.set_xlim(0.6, 6.4)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[V2, V1], xticklabels=["$V_2$", "$V_1$"], yticks=[])
save(fig)
