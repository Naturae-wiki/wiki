"""Proterozoic timeline to scale: eras, oxygen, iron formations, ice ages, continents and life.

Dates from the Wikipedia articles cited in content/geology/earth-history/proterozoic-eon.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, GREEN, OCHRE, save

fig, a = plt.subplots(figsize=(7.4, 4.3))
ROWS = ["eras", "oxygen", "banded iron", "ice ages", "continents", "quiet", "life"]
Y = {n: len(ROWS) - 1 - i for i, n in enumerate(ROWS)}


def bar(row, t0, t1, label, color, face=None, dy=0, h=0.56, size=10, at=None):
    y = Y[row] + dy
    a.barh(y, t0 - t1, left=t1, height=h, facecolor=face or "white", edgecolor=color, lw=1.3)
    x, ha, dyy = at or ((t0 + t1) / 2, "center", 0)
    a.text(x, y + dyy, label, ha=ha, va="center", fontsize=size, color=INK)


bar("eras", 2500, 1600, "Palaeoproterozoic", INK, size=9.5)
bar("eras", 1600, 1000, "Mesoprot.", INK, size=9.5)
bar("eras", 1000, 539, "Neoprot.", INK, size=9.5)
bar("oxygen", 2460, 2060, "first rise", BLUE, "#dfe9f0")
bar("oxygen", 850, 539, "second", BLUE, "#dfe9f0")
bar("banded iron", 2500, 1850, "common", RED, "#f1e0dc")
bar("banded iron", 717, 635, "returns", RED, "#f1e0dc", at=(745, "right", 0))
bar("ice ages", 2450, 2220, "Huronian", BLUE, "#dfe9f0", at=(2190, "left", 0))
bar("ice ages", 717, 660, "Cryogenian", BLUE, "#dfe9f0", at=(745, "right", 0))
bar("ice ages", 650, 635, "", BLUE, "#dfe9f0")
bar("continents", 2000, 1800, "Columbia forms", OCHRE, "#f3e8d6", at=(1770, "left", 0))
bar("continents", 1000, 750, "Rodinia", OCHRE, "#f3e8d6")
bar("quiet", 1800, 800, "boring billion", INK, "#eeeae2")
for t, s, ha, x in [(2100, "large cells", "left", 2070), (1200, "stromatolites", "center", 1200)]:
    a.plot(t, Y["life"] + .18, "o", color=GREEN, ms=6)
    a.text(x, Y["life"] + (.18 if ha == "left" else -.22), s, ha=ha, va="center", fontsize=10)
bar("life", 575, 539, "Ediacaran\nbiota", GREEN, "#dfe8d8", at=(600, "right", 0))
a.set_xlim(2520, 520)
a.set_ylim(-.7, 6.6)
a.set_yticks(list(Y.values()), list(Y))
a.tick_params(axis="y", length=0)
a.set_xticks([2500, 2000, 1500, 1000, 539])
a.set_xlabel("age (Ma)")
for s in ("top", "right", "left"):
    a.spines[s].set_visible(False)
a.grid(False)
save(fig)
