"""Merging tree of the continents that formed Pangaea; time runs upwards.

Used by content/geology/earth-history/assembly-of-pangaea.md. Horizontal position has no geographical meaning.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 5.6))
S = dict(solid_capstyle="round", solid_joinstyle="round")


def line(pts, col, lw):
    ax.plot(*zip(*pts), color=col, lw=lw, **S)


line([(1, 520), (1, 445), (2, 430)], BLUE, 3)                 # Laurentia
line([(3, 520), (3, 445), (2, 430)], BLUE, 3)                 # Baltica
line([(6.2, 480), (4.2, 465), (2, 430)], GREEN, 1.8)          # Avalonia
line([(2, 430), (2, 350), (3.7, 335)], BLUE, 5)               # Laurussia
line([(6.2, 520), (6.2, 350), (3.7, 335)], RED, 6)            # Gondwana
line([(8.8, 520), (8.8, 315), (3.7, 300)], OCHRE, 3)          # Siberia
line([(3.7, 335), (3.7, 175)], INK, 8)
line([(3.7, 175), (2.6, 158)], INK, 4)
line([(3.7, 175), (4.8, 158)], INK, 4)
for x, t, s in ((1, 527, "Laurentia"), (3, 527, "Baltica"), (6.2, 527, "Gondwana"), (8.8, 527, "Siberia")):
    ax.text(x, t, s, ha="center", va="top", fontsize=11)
ax.text(4.3, 476, "Avalonia", fontsize=10, ha="center", va="top", color=GREEN)
T = dict(fontsize=10, va="center")
ax.text(2.35, 415, "Caledonian collision", **T)
ax.text(1.75, 385, "Laurussia", ha="right", fontsize=11, va="center")
ax.text(3.35, 305, "Variscan and\nAlleghanian\ncollision", ha="right", **T)
ax.text(6.0, 294, "Uralian collision", **T)
ax.text(4.0, 235, "Pangaea", fontsize=13, va="center")
ax.text(4.0, 184, "break-up begins", **T)
ax.set_ylim(150, 545); ax.invert_yaxis()
ax.set_xlim(-0.2, 9.8)
ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
ax.set_yticks([500, 400, 300, 200])
ax.set_ylabel("age (Ma)")
save(fig)
