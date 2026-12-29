import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Six stages in the making of an n-channel transistor (cross-section, thicknesses not to scale).
fig, axs = plt.subplots(2, 3, figsize=(10, 5.6))
OX, POLY, RES, MET, SI, ND = "#cfe0ea", "#b9695c", "#e8c98c", "#55504b", "#f1eee9", "#a9c29a"


def r(ax, x, y, w, h, col, hatch=None):
    ax.add_patch(plt.Rectangle((x, y), w, h, fc=col, ec=INK, lw=.9, hatch=hatch))


def lab(ax, s, xy, at, **k):
    ax.annotate(s, xy=xy, xytext=at, ha="center", va="center", fontsize=9.5,
                arrowprops=dict(arrowstyle="-", lw=.8, color=INK, shrinkA=1, shrinkB=0), **k)


for i, ax in enumerate(axs.flat):
    r(ax, 0, 0, 10, 2, SI); ax.text(5, .55, "p-type silicon" if i == 0 else "p", ha="center", va="center", fontsize=9.5)
    if i == 0:
        r(ax, 0, 2, 10, .7, OX); r(ax, 0, 2.7, 10, .7, RES)
        r(ax, 0, 4.4, 2, .25, INK); r(ax, 8, 4.4, 2, .25, INK)
        for x in (3, 5, 7):
            ax.annotate("", xy=(x, 3.45), xytext=(x, 5.4), arrowprops=dict(arrowstyle="-|>", lw=1.1, color=OCHRE))
        ax.text(1, 4.95, "mask", ha="center", fontsize=9.5); ax.text(6, 4.95, "light", ha="center", fontsize=9.5)
        ax.text(5, 3.05, "resist", ha="center", va="center", fontsize=9.5, bbox=dict(fc=RES, ec="none", pad=1)); ax.text(5, 2.35, "oxide", ha="center", va="center", fontsize=9.5)
        continue
    for x in (0, 8):
        r(ax, x, 2, 2, .7, OX)
        if i == 1: r(ax, x, 2.7, 2, .7, RES)
    if i == 1: continue
    if i >= 3:
        for x in (2, 5.7):
            r(ax, x, 1.35, 2.3, .65, ND); ax.text(x + 1.15, 1.67, "n", ha="center", va="center", fontsize=9.5)
    if i < 4:
        r(ax, 4.2, 2, 1.6, .14, OX); r(ax, 4.2, 2.14, 1.6, .8, POLY)
    if i == 2:
        lab(ax, "polysilicon gate", (5, 2.95), (5, 4.1)); lab(ax, "gate oxide", (5.8, 2.07), (7, 3.2))
    if i == 3:
        for x in (.8, 3.1, 5, 6.9, 9.2):
            ax.annotate("", xy=(x, 3.1 if x in (.8, 5, 9.2) else 2.1), xytext=(x, 4.4), arrowprops=dict(arrowstyle="-|>", lw=1.1, color=RED))
        ax.text(5, 4.75, "donor ions", ha="center", fontsize=9.5)
    if i >= 4:
        for x, w in ((0, 2.7), (3.5, 3.), (7.3, 2.7)):
            r(ax, x, 2, w, 1.7, OX)
        r(ax, 4.2, 2.14, 1.6, .8, POLY); ax.plot([4.2, 5.8], [2.07, 2.07], lw=.1, color=INK)
    if i == 4:
        lab(ax, "contact hole", (3.1, 3.2), (3.1, 4.5)); lab(ax, "insulator", (8.6, 3.2), (8.4, 4.5))
    if i == 5:
        for x, s in ((3.1, "source"), (6.9, "drain")):
            ax.add_patch(plt.Polygon([(x - .8, 4.3), (x + .8, 4.3), (x + .8, 3.7), (x + .4, 3.7), (x + .4, 2), (x - .4, 2), (x - .4, 3.7), (x - .8, 3.7)], fc=MET, ec=INK, lw=.9))
            ax.text(x, 4.7, s, ha="center", fontsize=9.5)
for ax, t in zip(axs.flat, ("1. expose", "2. etch", "3. gate",
                            "4. implant", "5. insulate", "6. metal")):
    ax.set(xlim=(-.1, 10.1), ylim=(-.1, 5.6)); ax.axis("off"); ax.set_title(t, fontsize=11)
fig.tight_layout(); save(fig)
