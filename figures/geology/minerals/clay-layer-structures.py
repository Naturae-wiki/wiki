"""Clay minerals: layer stacking drawn to vertical scale, and cation-exchange capacities."""
import sys
from pathlib import Path as FilePath
sys.path.insert(0, str(next(p for p in FilePath(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, OCHRE, save
from matplotlib.path import Path
from matplotlib.patches import PathPatch

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.3), gridspec_kw=dict(width_ratios=[2.5, 1]))
H = 0.22  # height of one sheet, nm
W = 0.92
tets, octs = [], []


def tet(x, y, up=True):
    w = W / 4
    base, tip = (y, y + H) if up else (y + H, y)
    tets.extend([Path([(x + i * w, base), (x + (i + 1) * w, base), (x + (i + 0.5) * w, tip), (x + i * w, base)],
                [1, 2, 2, 79]) for i in range(4)])


def octa(x, y):
    octs.append(Path([(x, y), (x + W, y), (x + W, y + H), (x, y + H), (x, y)], [1, 2, 2, 2, 79]))


def layer21(x, y):
    tet(x, y); octa(x, y + H); tet(x, y + 2 * H, up=False)


def spacing(x, y, d):
    ax.annotate("", xy=(x + W + 0.07, y), xytext=(x + W + 0.07, y + d),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1, shrinkA=0, shrinkB=0))
    ax.text(x + W + 0.11, y + d / 2, f"{d:.1f}", va="center", fontsize=8)


# kaolinite
x = 0
for k in range(3):
    tet(x, 0.72 * k); octa(x, 0.72 * k + H)
spacing(x, 0, 0.72)
# illite
x = 1.45
for k in range(2):
    layer21(x, k)
ax.plot([x + 0.14 + 0.21 * i for i in range(4)], [0.83] * 4, "o", ms=6, color=INK)
spacing(x, 0, 1.0)
ax.text(x + W / 2, 1.72, "K⁺ between layers", ha="center", fontsize=8)
# smectite
x = 2.9
for k in range(2):
    layer21(x, 1.5 * k)
water = [(0.1, 0.8), (0.3, 1.3), (0.5, 0.82), (0.72, 1.32), (0.84, 0.9), (0.08, 1.12), (0.55, 1.35), (0.3, 0.92), (0.86, 1.18)]
ax.plot([x + p[0] for p in water], [p[1] for p in water], "o", ms=4, mfc="white", mec=BLUE)
ax.plot([x + 0.25, x + 0.66], [1.08, 1.08], "o", ms=6, color=RED)
spacing(x, 0, 1.5)
# chlorite
x = 4.35
for k in range(2):
    layer21(x, 1.4 * k)
octa(x, 0.92)
spacing(x, 0, 1.4)
for paths, colour in ((tets, OCHRE), (octs, "#a9c0d0")):
    ax.add_patch(PathPatch(Path.make_compound_path(*paths), fc=colour, ec=INK, lw=0.7, clip_on=False))
for x, t in ((0, "Kaolinite\n1:1"), (1.45, "Illite\n2:1"), (2.9, "Smectite\n2:1, with water"), (4.35, "Chlorite\n2:1 + 1")):
    ax.text(x + W / 2, -0.08, t, ha="center", va="top", fontsize=9.5)
ax.set_xlim(-0.05, 5.65); ax.set_ylim(-0.5, 2.3); ax.axis("off")

names = ["kaolinite", "illite", "chlorite", "smectite", "vermiculite"]
cec = [3, 25, 40, 85, 150]
bx.barh(range(5), cec, color=BLUE, alpha=0.7, height=0.55)
for i, c in enumerate(cec):
    bx.text(c + 4, i, str(c), va="center", fontsize=9)
bx.set_yticks(range(5), names); bx.set_xlim(0, 180); bx.set_xticks([])
bx.spines["bottom"].set_visible(False)
bx.set_xlabel("exchange capacity (cmol/kg)")
fig.tight_layout()
save(fig)
