"""Graphene's honeycomb as a triangular lattice plus a two-atom basis: primitive vectors,
a primitive cell (parallelogram), the Wigner-Seitz cell (hexagon) and a rectangular
conventional cell, each holding a whole number of lattice points."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save

a1 = np.array([1.0, 0.0])
a2 = np.array([0.5, np.sqrt(3) / 2])
dB = (a1 + a2) / 3                      # second basis atom, bond length 1/sqrt(3)

fig, ax = plt.subplots(figsize=(6.4, 4.6))
box = (-1.3, 3.3, -1.0, 2.6)
inside = lambda p: box[0] - 0.2 < p[0] < box[1] + 0.2 and box[2] - 0.2 < p[1] < box[3] + 0.2

A, B = [], []
for n1 in range(-4, 7):
    for n2 in range(-3, 5):
        R = n1 * a1 + n2 * a2
        if inside(R):
            A.append(R)
        if inside(R + dB):
            B.append(R + dB)
A, B = np.array(A), np.array(B)

# bonds: each B atom to its three A neighbours
for b in B:
    for d in (dB, dB - a1, dB - a2):
        p = b - d
        ax.plot([b[0], p[0]], [b[1], p[1]], color="#b9b2aa", lw=1, zorder=1)

ax.plot(A[:, 0], A[:, 1], "o", color=INK, ms=7, zorder=3)
ax.plot(B[:, 0], B[:, 1], "o", mfc="white", mec=INK, mew=1.5, ms=7, zorder=3)

# primitive cell spanned by a1, a2 at the origin
o = np.array([0.0, 0.0])
cell = np.array([o, a1, a1 + a2, a2, o])
ax.plot(cell[:, 0], cell[:, 1], "-", color=RED, lw=2, zorder=2)
arrow(ax, o, a1, color=RED, lw=2.5)
arrow(ax, o, a2, color=RED, lw=2.5)
ax.text(0.5, -0.22, r"$\vec a_1$", color=RED, fontsize=13, ha="center")
ax.text(0.07, 0.6, r"$\vec a_2$", color=RED, fontsize=13, ha="left")

# Wigner-Seitz cell around the lattice point c
c = 2 * a1 + a2
ang = np.deg2rad(30 + 60 * np.arange(7))
ws = c + np.c_[np.cos(ang), np.sin(ang)] / np.sqrt(3)
ax.plot(ws[:, 0], ws[:, 1], "--", color=BLUE, lw=2, zorder=2)

# conventional rectangular cell, sides a1 and 2 a2 - a1, corner at the lattice point -a1
r0 = -a1
h = 2 * a2 - a1
rect = np.array([r0, r0 + a1, r0 + a1 + h, r0 + h, r0])
ax.plot(rect[:, 0], rect[:, 1], ":", color=GREEN, lw=2.2, zorder=2)

ax.set_xlim(box[0], box[1])
ax.set_ylim(box[2], box[3])
bare(ax)

fig.tight_layout()
save(fig)

# Keep the SVG small: drop the DOCTYPE line (the wiki checks reject it) and round coordinates.
out = Path(__file__).with_suffix(".svg")
svg = out.read_text()
start = svg.find("<!DOCTYPE")
if start >= 0:
    svg = svg[:start] + svg[svg.find(">", start) + 2:]
svg = re.sub(r"\b(\d{2,}\.\d{2})\d+", r"\1", svg)  # page coordinates only, not glyph scales
out.write_text(svg)
