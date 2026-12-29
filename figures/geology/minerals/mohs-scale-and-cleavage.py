"""Left: Mohs number against sclerometer hardness. Right: outlines of cleavage fragments."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from matplotlib.collections import LineCollection
from naturae import plt, np, INK, RED, BLUE, save

names = ["talc", "gypsum", "calcite", "fluorite", "apatite", "orthoclase", "quartz", "topaz", "corundum", "diamond"]
absolute = [1, 2, 14, 21, 48, 72, 100, 200, 400, 1500]
fig = plt.figure(figsize=(7.6, 4.3))
ax = fig.add_axes([0.08, 0.13, 0.48, 0.82])
ax.plot(range(1, 11), absolute, "o-", color=BLUE, lw=1.3)
for i, (n, a) in enumerate(zip(names, absolute), 1):
    right = i <= 9
    ax.annotate(n, (i, a), xytext=(7, -9) if right else (-8, 0), textcoords="offset points",
                ha="left" if right else "right", fontsize=9.5)
ax.set_yscale("log")
ax.set_xlim(0.5, 11.2)
ax.set_xticks(range(1, 11))
ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
ax.minorticks_off()
ax.set_xlabel("Mohs hardness")
ax.set_ylabel("absolute hardness")

bx = fig.add_axes([0.60, 0.02, 0.40, 0.96])
bx.set_aspect("equal")
bx.axis("off")


def lattice(x0, y0, dirs, title, sub):
    """A square window crossed by the traces of cleavage planes at the given angles (degrees)."""
    w = 1.0
    box = plt.Rectangle((x0, y0), w, w, fill=False, ec=INK, lw=1.4)
    bx.add_patch(box)
    c = np.array([x0 + w / 2, y0 + w / 2])
    segs = []
    for d in dirs:
        t = np.radians(d)
        u, nrm = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
        for k in np.arange(-3, 4) * 0.2:
            p = c + (k + 0.1) * nrm
            segs.append([p - u, p + u])
    lc = LineCollection(segs, colors=RED, linewidths=1)
    bx.add_collection(lc)
    lc.set_clip_path(box)
    bx.text(x0 + w / 2, y0 + w + 0.06, title, ha="center", va="bottom", fontsize=10)
    bx.text(x0 + w / 2, y0 - 0.06, sub, ha="center", va="top", fontsize=9)


lattice(0, 1.85, [0], "mica", "one")
lattice(1.45, 1.85, [0, 90], "pyroxene", "90°")
lattice(0, 0, [28, -28], "amphibole", "56°, 124°")
bx.set_xlim(-0.15, 2.65)
bx.set_ylim(-0.3, 3.15)
# conchoidal fracture: curved ribs, no planes
box = plt.Rectangle((1.45, 0), 1, 1, fill=False, ec=INK, lw=1.4)
bx.add_patch(box)
a = np.linspace(-np.pi / 2 - 0.4, 0.3, 14)
lc = LineCollection([np.c_[1.55 + r * np.cos(a), 0.95 + 0.85 * r * np.sin(a)] for r in np.arange(0.25, 1.5, 0.19)],
                    colors=BLUE, linewidths=1)
bx.add_collection(lc)
lc.set_clip_path(box)
bx.text(1.95, 1.06, "quartz", ha="center", va="bottom", fontsize=10)
bx.text(1.95, -0.06, "none", ha="center", va="top", fontsize=9)
save(fig)
