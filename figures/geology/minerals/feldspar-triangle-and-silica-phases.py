"""Left: feldspar compositions in the Or-Ab-An triangle. Right: silica phase diagram (simplified)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.4), gridspec_kw=dict(width_ratios=[1.15, 1]))


def pt(ab, an, k):
    """Position of a composition: albite left, anorthite right, K-feldspar at the top."""
    s = ab + an + k
    return ((an + 0.5 * k) / s, k * np.sqrt(3) / 2 / s)


# schematic field of high-temperature solid solution
field = [(100, 0, 0), (0, 0, 100), (0, 5, 95), (28, 7, 65), (52, 10, 38), (56, 22, 22), (46, 44, 10), (20, 75, 5), (0, 97, 3), (0, 100, 0)]
P = np.array([pt(*f) for f in field])
ax.fill(P[:, 0], P[:, 1], fc="#d9c49a", ec=OCHRE, lw=1)
tri = np.array([pt(100, 0, 0), pt(0, 100, 0), pt(0, 0, 100), pt(100, 0, 0)])
ax.plot(tri[:, 0], tri[:, 1], color=INK, lw=1.4)
for x in (10, 30, 50, 70, 90):
    ax.plot([x / 100] * 2, [-0.02, 0.02], color=INK, lw=1.2)
    ax.text(x / 100, -0.035, str(x), ha="center", va="top", fontsize=8.5)
for x, n, y in ((0.2, "oligoclase", -0.115), (0.4, "andesine", -0.165), (0.6, "labradorite", -0.115), (0.8, "bytownite", -0.165)):
    ax.text(x, y, n, ha="center", va="center", fontsize=8.5)
ax.text(-0.02, -0.04, "albite\n(Na)", ha="right", va="center")
ax.text(1.02, -0.04, "anorthite\n(Ca)", ha="left", va="center")
ax.text(0.5, 0.9, "K-feldspar (K)", ha="center")
ax.text(0.19, 0.46, "alkali feldspars", rotation=60, ha="center", va="center", fontsize=10)
ax.text(0.27, 0.05, "plagioclase", ha="center", fontsize=10)
ax.text(0.62, 0.3, "two\nfeldspars", ha="center", va="center", fontsize=10)
bare(ax); ax.set_xlim(-0.25, 1.3)

t = np.array([0, 1200])
bx.plot(t, 2.5 + 0.0011 * (t - 700), color=INK)
bx.plot([573, 1200], [0, (1200 - 573) / 260], color=BLUE, ls="--")
bx.plot([700], [2.5], "o", color=INK, ms=5)
bx.plot([573], [0], "s", color=BLUE, ms=6, clip_on=False)
bx.text(520, 3.0, "coesite", ha="center")
bx.text(330, 1.1, "α-quartz", ha="center")
bx.text(1010, 0.55, "β-quartz", ha="center")
bx.set_xlim(0, 1200); bx.set_ylim(0, 3.6)
bx.set_xticks([0, 400, 800, 1200]); bx.set_yticks([0, 1, 2, 3])
bx.set_xlabel("temperature (°C)"); bx.set_ylabel("pressure (GPa)")
g = 9.81e-6  # GPa per km per (kg/m3)
for z in (60, 90):
    p = g * (2800 * min(z, 35) + 3300 * max(z - 35, 0))
    bx.plot([1170, 1200], [p, p], color=INK, lw=1)
    bx.text(1215, p, f"{z} km", va="center", fontsize=9)
fig.tight_layout()
save(fig)
