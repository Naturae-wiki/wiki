"""Pressure-temperature conditions of the three groups of Archean TTG magmas, with straight geotherms.

Used by content/geology/earth-history/archean-eon.md. Depth = P / (rho g) with rho = 3000 kg/m3.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

G = 3000 * 9.81 * 1000 / 1e9   # GPa per km
fig, ax = plt.subplots(figsize=(6.4, 5.0))
for grad in (30, 20, 10):
    zmax = min(90, 1000 / grad)
    ax.plot([0, grad * zmax], [0, zmax], color=INK, lw=1.3, ls="--")
ax.text(270, 4.5, "30 °C/km", ha="left", fontsize=10)
ax.text(515, 29.7, "20 °C/km", ha="right", fontsize=10)
ax.text(320, 41, "10 °C/km", ha="right", fontsize=10)
boxes = ((1.0, 1.2, OCHRE, "//", "low"), (1.4, 1.6, GREEN, "..", "medium"),
         (2.0, 2.5, BLUE, "\\\\", "high"))
for p0, p1, col, hatch, name in boxes:
    ax.fill_between([700, 1000], p0 / G, p1 / G, facecolor=col, alpha=0.35, lw=0)
    ax.fill_between([700, 1000], p0 / G, p1 / G, facecolor="none", edgecolor=col, lw=1.5)
    ax.text(1015, (p0 + p1) / 2 / G, name, va="center", fontsize=11, color=INK)
ax.axvspan(700, 1000, color=RED, alpha=0.08, lw=0)
ax.text(850, 4, "wet basalt\nmelts", ha="center", va="center", fontsize=10, color=RED)
ax.set_xlim(0, 1300)
ax.set_ylim(90, 0)
ax.set_xticks([0, 400, 700, 1000])
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_xlabel("temperature (°C)")
ax.set_ylabel("depth (km)")
ax2 = ax.twinx()
ax2.spines["right"].set_visible(True)
ax2.set_ylim(90 * G, 0)
ax2.set_yticks([0, 1, 2])
ax2.set_ylabel("pressure (GPa)")
save(fig)
