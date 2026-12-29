import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Cone r = rho/4; unrolled polar angle a = phi/4. Points at rho = 1, a = -pi/8 and +pi/8.
q = np.pi / 8
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.9))

# unrolled sector, apex at the top, opening downwards
sec = lambda rho, a: (rho * np.sin(a), -rho * np.cos(a))
t = np.linspace(-np.pi / 4, np.pi / 4, 60)
x, y = sec(1.25, t)
ax.fill(np.r_[0, x, 0], np.r_[0, y, 0], color=OCHRE, alpha=0.12, lw=0)
ax.plot(np.r_[0, x, 0], np.r_[0, y, 0], color=INK, lw=1.2)
a = np.linspace(-q, q, 80)
chord = np.cos(q) / np.cos(a)
ax.plot(*sec(1, a), color=BLUE)
ax.plot(*sec(chord, a), color=RED)
for s in (-q, q):
    ax.plot(*np.array([[0, 0], sec(1, s)]).T, color=INK, lw=0.8, ls=":")
    ax.plot(*sec(1, s), "o", color=INK, ms=5)
ax.text(0, -0.87, "0.765", color=RED, ha="center", va="bottom")
ax.text(0, -1.03, "0.785", color=BLUE, ha="center", va="top")
bare(ax)

# cone in space, seen from the side and above; z axis up, apex at the origin
el = np.radians(22)
h = np.sqrt(1 - 1 / 16)
def view(rho, phi):
    X, Y, Z = rho / 4 * np.sin(phi), -rho / 4 * np.cos(phi), -rho * h
    return X, Z * np.cos(el) + Y * np.sin(el)
p = np.linspace(-np.pi, np.pi, 120)
bx.plot(*view(1.25, p), color=INK, lw=1.0)
xx, yy = view(1.25, p)
# contour generators: extreme directions seen from the apex
i, j = np.argmin(np.arctan2(xx, -yy)), np.argmax(np.arctan2(xx, -yy))
for k in (i, j):
    bx.plot([0, xx[k]], [0, yy[k]], color=INK, lw=1.2)
phi = 4 * a
bx.plot(*view(1, phi), color=BLUE)
bx.plot(*view(chord, phi), color=RED)
for s in (-np.pi / 2, np.pi / 2):
    bx.plot(*view(1, s), "o", color=INK, ms=5)
bare(bx)
save(fig)
