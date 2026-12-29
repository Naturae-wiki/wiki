"""Pyroxene and amphibole seen along the chains, to a common scale, with staircase cleavage between the I-beams."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from matplotlib.collections import PolyCollection
from naturae import plt, np, INK, RED, save

fig, axes = plt.subplots(1, 2, figsize=(7.4, 4.5))
# d = a sin(beta): height of the cell across the chains; b: width of the cell (nm)
cells = [("pyroxene (diopside)", 0.9391, 0.8899, 1), ("amphibole (tremolite)", 0.9533, 1.8048, 2)]
W, H = 2.9, 2.9
for ax, (name, d, b, n) in zip(axes, cells):
    ax.set_aspect("equal")
    ax.axis("off")
    frame = plt.Rectangle((-W / 2, -H / 2), W, H, fill=False, ec="none")
    ax.add_patch(frame)
    # one I-beam (pair of chains back to back) at every point of the centred lattice; schematic outline
    outer, inner, t = 0.40 * b, 0.30 * b, 0.17 * d
    prof = np.array([(-inner, 0), (-outer, t), (outer, t), (inner, 0), (outer, -t), (-outer, -t)])
    pts = [((i + (j % 2) / 2) * b, j * d / 2) for i in range(-2, 3) for j in range(-4, 5)
           if abs((i + (j % 2) / 2) * b) < W / 2 + outer and abs(j * d / 2) < H / 2 + t]
    beams = PolyCollection([prof + q for q in pts], facecolors="#b3c0c8", edgecolors=INK, linewidths=0.8)
    ax.add_collection(beams)
    beams.set_clip_path(frame)
    # cleavage steps through the gaps: half a cell along b, then half a cell across the chains
    for sg, ls in ((1, "-"), (-1, (0, (3, 1.2)))):
        path = []
        for k in range(-7, 8):
            path += [(sg * (k + 1) * b / 2, (k - 0.5) * d / 2), (sg * (k + 1) * b / 2, (k + 0.5) * d / 2)]
        path = np.array(path)
        ln, = ax.plot(path[:, 0], path[:, 1], color=RED, lw=2.4, ls=ls)
        ln.set_clip_path(frame)
        # mean direction of the steps
        s = d / b
        x = np.array([-W, W])
        ln, = ax.plot(x, sg * s * (x) - s * b / 2, color=INK, lw=1, ls=":")
        ln.set_clip_path(frame)
    ang = 2 * np.degrees(np.arctan(s))
    ax.set_xlim(-W / 2, W / 2)
    ax.set_ylim(-H / 2 - 0.25, H / 2 + 0.3)
    small = min(ang, 180 - ang)
    ax.set_title(f"{name}\ncleavage planes at {small:.0f}° and {180 - small:.0f}°", fontsize=10.5)
axes[0].plot([-W / 2, -W / 2 + 1], [-H / 2 - 0.13] * 2, color=INK, lw=2.5)
axes[0].text(-W / 2 + 1.08, -H / 2 - 0.13, "1 nm", va="center", fontsize=10)
fig.subplots_adjust(left=0.01, right=0.99, top=0.88, bottom=0.01, wspace=0.05)
save(fig)
