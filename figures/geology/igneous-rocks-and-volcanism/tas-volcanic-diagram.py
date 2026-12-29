"""TAS diagram for volcanic rocks, after the coordinates of the IUGS scheme."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7.6, 5.0))
lines = [
    [(41, 0), (41, 7), (45, 9.4), (48.4, 11.5), (52.5, 14)],
    [(41, 3), (45, 3), (45, 0)], [(45, 3), (45, 5), (52, 5), (57, 5.9), (63, 7), (69, 8), (77, 0)],
    [(52, 0), (52, 5)], [(57, 0), (57, 5.9)], [(63, 0), (63, 7)], [(69, 8), (69, 13)],
    [(45, 5), (49.4, 7.3), (53, 9.3), (57.6, 11.7), (61, 13.5)],
    [(52, 5), (49.4, 7.3), (45, 9.4)], [(57, 5.9), (53, 9.3), (48.4, 11.5)], [(63, 7), (57.6, 11.7), (52.5, 14)],
]
for p in lines:
    ax.plot(*zip(*p), color=INK, lw=1)
for x, y, s in [(43, 1.5, "picro-\nbasalt"), (48.5, 2.5, "basalt"), (54.5, 2.5, "basaltic\nandesite"), (60, 2.5, "andesite"),
                (67, 3.5, "dacite"), (73.6, 8.0, "rhyolite"), (64.4, 10.3, "trachyte,\ntrachydacite"), (49, 5.8, "S1"), (53, 7.1, "S2"),
                (57.8, 8.7, "S3"), (45.2, 6.9, "U1"), (49.1, 9.4, "U2"), (53, 11.6, "U3"), (56.6, 13.6, "phonolite"), (44.2, 12, "foidite")]:
    ax.text(x, y, s, ha="center", va="center", fontsize=9.5)
ax.plot(50.6, 4.1, "o", mfc="none", mec=RED, mew=1.8, ms=8)
ax.plot(52.6, 4.26, "o", color=RED, ms=8)
ax.text(49.9, 4.1, "raw", fontsize=9, color=RED, ha="right", va="center")
ax.text(53.4, 4.26, "dry", fontsize=9, color=RED, va="center")
ax.set_xlim(38, 78)
ax.set_ylim(0, 15)
ax.set_xticks([41, 45, 52, 57, 63, 69, 77])
ax.set_xlabel("silica, SiO₂ (weight per cent)")
ax.set_ylabel("Na₂O + K₂O (weight per cent)")
save(fig)
