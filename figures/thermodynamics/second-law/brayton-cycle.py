"""Brayton cycle on the p-V diagram. Used by content/thermodynamics/second-law/stirling-and-brayton-cycles.md.

Run: python figures/thermodynamics/second-law/brayton-cycle.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, rp = 1.4, 8.0
p1, p2 = 1.0, rp
V1 = 4.0
V2 = V1 * (p1 / p2) ** (1 / g)
V3 = 2.5 * V2
V4 = V3 * (p2 / p1) ** (1 / g)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
p = np.linspace(p1, p2, 100)
ax.plot(V1 * (p1 / p) ** (1 / g), p, color=INK)
ax.plot(V4 * (p1 / p) ** (1 / g), p, color=INK)
ax.plot([V2, V3], [p2, p2], color=RED, lw=2.5)
ax.plot([V1, V4], [p1, p1], color=BLUE, lw=2.5)
ax.text(V2, p2 * 1.04, "combustion $Q_h$", color=RED)
ax.text(V1, p1 + 0.3, "exhaust $Q_c$", color=BLUE)
ax.text(1.65, 4, "compressor", fontsize=9)
ax.text(4.0, 4, "turbine", fontsize=9)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0, 9))
save(fig)
