"""Mohs hardness against specific gravity for common non-silicate minerals, by group."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# name: (specific gravity, Mohs hardness, label offset in points, horizontal alignment)
GROUPS = [
    ("oxides", "s", BLUE, {"magnetite": (5.17, 6.0, (-7, -13), "right"), "hematite": (5.26, 5.75, (7, -11), "left"),
                           "corundum": (4.0, 9.0, (8, -4), "left")}),
    ("sulfides", "D", RED, {"pyrite": (5.02, 6.25, (-7, 3), "right"), "chalcopyrite": (4.2, 3.75, (9, 1), "left"),
                            "sphalerite": (4.0, 3.75, (-7, -11), "right"), "galena": (7.4, 2.5, (0, -16), "center")}),
    ("sulfates", "^", GREEN, {"gypsum": (2.32, 1.9, (8, -8), "left"), "barite": (4.5, 3.25, (8, -8), "left")}),
    ("halides", "o", OCHRE, {"halite": (2.17, 2.25, (-8, 4), "right"), "fluorite": (3.18, 4.0, (0, 9), "center")}),
    ("native elements", "*", INK, {"gold": (17.2, 2.75, (0, 9), "center"), "diamond": (3.5, 10.0, (-9, -5), "right"),
                                   "graphite": (2.2, 1.4, (-7, -12), "center")}),
]
fig, ax = plt.subplots(figsize=(6.8, 4.5))
ax.axvspan(2.5, 3.5, color=INK, alpha=0.10, lw=0)
ax.text(2.96, 7.4, "typical\nrock-forming\nminerals", ha="center", va="center", fontsize=9)
for name, mk, col, pts in GROUPS:
    v = list(pts.values())
    ax.plot([p[0] for p in v], [p[1] for p in v], mk, color=col, ms=11 if mk == "*" else 7, label=name)
    for lab, (x, y, off, ha) in pts.items():
        ax.annotate(lab, (x, y), xytext=off, textcoords="offset points", ha=ha, fontsize=9.5)
ax.set_xscale("log")
ax.set_xlim(1.6, 22)
ax.set_ylim(0.5, 10.6)
ax.set_xticks([2, 3, 5, 10, 20], ["2", "3", "5", "10", "20"])
ax.minorticks_off()
ax.set_yticks([2, 4, 6, 8, 10])
ax.set_xlabel("specific gravity (log scale)")
ax.set_ylabel("Mohs hardness")
ax.legend(loc="upper right", fontsize=9.5)
save(fig)
