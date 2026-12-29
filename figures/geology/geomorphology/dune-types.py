import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Plan views of four dune types (sketch). Teeth/thick lines mark slip faces.
from matplotlib.patches import Polygon
SAND = "#ecdfc4"
fig, axs = plt.subplots(1, 4, figsize=(11, 3.6))
for ax in axs:
    ax.set_xlim(0, 10)
    ax.set_ylim(-2.2, 10)
    bare(ax)


def shape(ax, x, y):
    ax.add_patch(Polygon(np.c_[x, y], closed=True, facecolor=SAND, edgecolor=INK, lw=1))


def slip(ax, x, y):
    ax.plot(x, y, color=RED, lw=3, solid_capstyle="round")


def barchan(ax, cx, cy, s):
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 14)
    ox, oy = 2.2 * np.cos(th), 1.7 * np.sin(th)
    ix, iy = 1.15 * np.cos(th), 1.25 * np.sin(th)
    # horns point downwind (+x)
    X = np.r_[ox, 1.9, ix[::-1], 1.9]
    Y = np.r_[oy, -1.45, iy[::-1], 1.45]
    shape(ax, cx + s * X, cy + s * Y)
    slip(ax, cx + s * ix, cy + s * iy)


ax = axs[0]
for c in ((3.6, 6.9, 1.15), (7.2, 3.2, 0.95), (2.9, 1.9, 0.7)):
    barchan(ax, *c)
arrow(ax, (0.2, 9.5), (2.6, 0))
ax.text(5, -1.1, "barchan\none wind, little sand", ha="center", va="center")

ax = axs[1]
y = np.linspace(0.3, 8.6, 16)
for x0 in (1.2, 4.2, 7.2):
    lee = x0 + 1.9 + 0.3 * np.sin(1.3 * y + x0)
    shape(ax, np.r_[lee - 1.9 + 0.1 * np.sin(y), lee[::-1]], np.r_[y, y[::-1]])
    slip(ax, lee, y)
arrow(ax, (0.2, 9.5), (2.6, 0))
ax.text(5, -1.1, "transverse\none wind, much sand", ha="center", va="center")

ax = axs[2]
x = np.linspace(0.2, 9.8, 20)
for y0 in (1.4, 4.2, 7.0):
    c = y0 + 0.22 * np.sin(1.7 * x + y0)
    shape(ax, np.r_[x, x[::-1]], np.r_[c + 0.65, (c - 0.65)[::-1]])
    slip(ax, x, c)
arrow(ax, (0.2, 9.9), (2.5, -0.9))
arrow(ax, (0.2, 8.2), (2.5, 0.9))
ax.text(5, -1.1, "linear (seif)\ntwo wind directions", ha="center", va="center")

ax = axs[3]
cx, cy = 5, 4.2
ang = np.radians([80, 205, 325])
P = []
for i, a in enumerate(ang):
    P.append((cx + 4.2 * np.cos(a), cy + 4.2 * np.sin(a)))
    b = (a + (ang[(i + 1) % 3] + (2 * np.pi if i == 2 else 0))) / 2
    P.append((cx + 1.5 * np.cos(b), cy + 1.5 * np.sin(b)))
P = np.array(P)
shape(ax, P[:, 0], P[:, 1])
for a in ang:
    r = np.linspace(0, 3.9, 8)
    b = a + 0.12 * np.sin(1.5 * r)
    slip(ax, cx + r * np.cos(b), cy + r * np.sin(b))
for s, v in (((0.4, 8.6), (1.6, -1.2)), ((9.6, 8.2), (-1.7, -1.0)), ((5, 0), (0, 1.5))):
    arrow(ax, s, v)
ax.text(5, -1.1, "star\nmany wind directions", ha="center", va="center")
fig.tight_layout(w_pad=0.6)
save(fig)
