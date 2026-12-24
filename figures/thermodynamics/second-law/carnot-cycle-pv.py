"""Carnot cycle on the p-V diagram. Used by content/thermodynamics/second-law/carnot-cycle.md.

Run: python figures/thermodynamics/second-law/carnot-cycle-pv.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, Th, Tc = 1.4, 1.5, 1.0
V1, V2 = 1.0, 2.0
V3 = V2 * (Th / Tc) ** (1 / (g - 1))
V4 = V1 * (Th / Tc) ** (1 / (g - 1))
fig, ax = plt.subplots(figsize=(5.5, 3.6))
v = np.linspace(V1, V2, 50); ax.plot(v, Th / v, color=RED, label=r"isotherm $T_h$")
v = np.linspace(V2, V3, 50); ax.plot(v, Th * V2 ** (g - 1) / v**g, color=INK, label="adiabats")
v = np.linspace(V4, V3, 50); ax.plot(v, Tc / v, color=BLUE, label=r"isotherm $T_c$")
v = np.linspace(V1, V4, 50); ax.plot(v, Th * V1 ** (g - 1) / v**g, color=INK)
for (x, y), lab in zip([(V1, Th / V1), (V2, Th / V2), (V3, Tc / V3), (V4, Tc / V4)], "1234"):
    ax.plot(x, y, "o", color=INK, ms=4)
    dx, dy = (-0.18, -0.12) if lab == "4" else (0.1, 0.05)
    ax.text(x + dx, y + dy, lab)
ax.text(1.4, 1.2, "$Q_h$ in", color=RED)
ax.text(3.3, 0.14, "$Q_c$ out", color=BLUE)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[])
ax.legend()
save(fig)
