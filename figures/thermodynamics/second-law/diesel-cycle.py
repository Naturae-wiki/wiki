"""Diesel cycle on the p-V diagram. Used by content/thermodynamics/second-law/diesel-cycle.md.

Run: python figures/thermodynamics/second-law/diesel-cycle.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, r, rc = 1.4, 12.0, 2.0
V1, V2, V3 = r, 1.0, rc
p1 = 1.0
p2 = p1 * r**g
p4 = p2 * (V3 / V1) ** g
fig, ax = plt.subplots(figsize=(5.5, 3.6))
v = np.linspace(V2, V1, 100); ax.plot(v, p1 * (V1 / v) ** g, color=INK)
v = np.linspace(V3, V1, 100); ax.plot(v, p2 * (V3 / v) ** g, color=INK)
ax.plot([V2, V3], [p2, p2], color=RED, lw=2.5)
ax.plot([V1, V1], [p1, p4], color=BLUE, lw=2.5)
ax.text(V2, p2 * 1.05, "$Q_h$ at constant $p$", color=RED)
ax.text(V1 + 0.15, (p1 + p4) / 2, "$Q_c$", color=BLUE, va="center")
ax.set(xlabel="$V$", ylabel="$p$", xticks=[V2, V3, V1], xticklabels=["$V_2$", "$V_3$", "$V_1$"], yticks=[], ylim=(0, p2 * 1.2))
save(fig)
