"""The celestial sphere with the celestial equator, the ecliptic, the March equinox and the
right ascension and declination of a star. Used by
content/astrophysics/observational-foundations/celestial-coordinates.md.

Run: python figures/astrophysics/observational-foundations/equatorial-coordinates.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

# Camera: looking at the sphere from azimuth AZ and elevation EL (equatorial frame:
# x towards the March equinox, z towards the north celestial pole).
AZ, EL = np.radians(28), np.radians(20)
view = np.array([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)])
right = np.array([-np.sin(AZ), np.cos(AZ), 0.0])
up = np.cross(view, right)


def project(p):
    """Screen coordinates and depth (positive = front hemisphere) of 3D points p (3, n)."""
    p = np.asarray(p, dtype=float)
    return right @ p, up @ p, view @ p


def curve(ax, p, color, lw=1.6, ls="-", **kw):
    """Draw a curve on the sphere: solid in front, faint and dotted behind."""
    x, y, z = project(p)
    front = z >= -1e-9
    for mask, style, alpha in [(front, ls, 1.0), (~front, ":", 0.45)]:
        xs, ys = np.where(mask, x, np.nan), np.where(mask, y, np.nan)
        ax.plot(xs, ys, color=color, lw=lw if alpha == 1 else 1.0, ls=style, alpha=alpha, **kw)


def radec(a, d):
    return np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])


fig, ax = plt.subplots(figsize=(6.4, 5.6))
bare(ax)

# Sphere outline.
ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=INK, lw=1.0))
t = np.linspace(0, 2 * np.pi, 145)

# Celestial equator and ecliptic.
curve(ax, radec(t, 0 * t), BLUE, lw=2)
eps = np.radians(23.44)
curve(ax, np.array([np.cos(t), np.sin(t) * np.cos(eps), np.sin(t) * np.sin(eps)]), OCHRE, lw=1.6, ls="--")

# Polar axis.
for s in (1, -1):
    x, y, _ = project([[0, 0], [0, 0], [0, s * 1.18]])
    ax.plot(x, y, color=INK, lw=0.8)
x, y, _ = project([[0], [0], [1]])
ax.plot(x, y, "o", color=INK, ms=4)
ax.annotate("north celestial pole", (x[0], y[0]), xytext=(8, 4), textcoords="offset points")
x, y, _ = project([[0], [0], [-1]])
ax.plot(x, y, "o", color=INK, ms=4, alpha=0.5)
ax.annotate("south celestial pole", (x[0], y[0]), xytext=(8, -12), textcoords="offset points", alpha=0.7)

# Observer (Earth) at the centre.
ax.plot([0], [0], "o", color=INK, ms=5)
ax.annotate("Earth", (0, 0), xytext=(-34, -4), textcoords="offset points", fontsize=10)

# March equinox.
x, y, _ = project(radec(np.array([0.0]), np.array([0.0])))
ax.plot(x, y, "D", color=INK, ms=6)
ax.annotate("March\nequinox", (x[0], y[0]), xytext=(-62, -30), textcoords="offset points", fontsize=10)

# Star, hour circle through it, and the two angles.
A, D = np.radians(62), np.radians(38)
hc = np.linspace(-np.pi / 2, np.pi / 2, 73)
curve(ax, radec(A + 0 * hc, hc), INK, lw=0.9)
s_ra = np.linspace(0, A, 32)
curve(ax, radec(s_ra, 0 * s_ra), RED, lw=3.2)
s_de = np.linspace(0, D, 20)
curve(ax, radec(A + 0 * s_de, s_de), GREEN, lw=3.2)
x, y, _ = project(radec(np.array([A]), np.array([D])))
ax.plot(x, y, "*", color=INK, ms=16)
ax.annotate("star", (x[0], y[0]), xytext=(9, 4), textcoords="offset points")

# Line of sight from Earth to the star.
x, y, _ = project(np.c_[[0, 0, 0], radec(A, D)])
ax.plot(x, y, color=INK, lw=0.8, ls="--")

# Labels for the angles and circles.
x, y, _ = project(radec(np.array([A / 2]), np.array([0.0])))
ax.annotate(r"$\alpha$ (eastward)", (x[0], y[0]), xytext=(-20, -22), textcoords="offset points", color=RED)
x, y, _ = project(radec(np.array([A]), np.array([D / 2])))
ax.annotate(r"$\delta$", (x[0], y[0]), xytext=(-20, 4), textcoords="offset points", color=GREEN, fontsize=13)
x, y, _ = project(radec(np.array([np.radians(-62)]), np.array([0.0])))
ax.annotate("celestial equator", (x[0], y[0]), xytext=(-40, 8), textcoords="offset points", color=BLUE)
lam = np.radians(60)
p = np.array([np.cos(lam), np.sin(lam) * np.cos(eps), np.sin(lam) * np.sin(eps)])
x, y, _ = project(p[:, None])
ax.annotate("ecliptic", (x[0], y[0]), xytext=(16, -14), textcoords="offset points", color=OCHRE)
x, y, _ = project(radec(np.array([A]), np.array([np.radians(70)])))
ax.annotate("hour circle", (x[0], y[0]), xytext=(8, -4), textcoords="offset points", fontsize=10)

ax.set_xlim(-1.3, 1.3)
ax.set_ylim(-1.3, 1.3)
save(fig)
