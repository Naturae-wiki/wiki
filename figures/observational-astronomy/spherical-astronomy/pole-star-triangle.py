"""The astronomical triangle formed by the north celestial pole P and two stars X1 and X2, drawn in
orthographic projection with great-circle arcs computed on the unit sphere. Sides are the polar
distances 90 deg minus declination and the separation theta; the angle at P is the difference in
right ascension. Used by observational-astronomy/spherical-astronomy/spherical-trigonometry-in-astronomy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save, bare

GREY = "#8a837c"

tilt = np.radians(25)  # view from 25 deg above the equator


def proj(v):
    x, y, z = v
    return x, z * np.cos(tilt) + y * np.sin(tilt)


def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.array([np.cos(dec) * np.sin(ra), -np.cos(dec) * np.cos(ra), np.sin(dec)])


def arc(a, b, n=30):
    om = np.arccos(np.clip(a @ b, -1, 1))
    t = np.linspace(0, 1, n)[:, None]
    return (np.sin((1 - t) * om) * a + np.sin(t * om) * b) / np.sin(om)


P, X1, X2 = unit(0, 90), unit(-35, 15), unit(30, 40)
fig, ax = plt.subplots(figsize=(5.2, 5.0))
th = np.linspace(0, 2 * np.pi, 120)
ax.plot(np.cos(th), np.sin(th), color=GREY, lw=1)
eq = np.array([unit(r, 0) for r in np.linspace(-90, 90, 60)])
ax.plot(*proj(eq.T), color=GREY, lw=1, ls=":")
for a, b, c in [(P, X1, BLUE), (P, X2, BLUE), (X1, X2, RED)]:
    ax.plot(*proj(arc(a, b).T), color=c, lw=2.2)
for v, s, dx, dy in [(P, "P (celestial pole)", 0.05, 0.07), (X1, "X1", -0.13, -0.02), (X2, "X2", 0.06, 0.02)]:
    x, y = proj(v)
    ax.plot(x, y, "o", color=INK, ms=6)
    ax.text(x + dx, y + dy, s, fontsize=13, ha="left" if dx > 0 else "right")
ax.text(-0.42, 0.58, "90° − δ1", fontsize=13, color=BLUE, ha="right")
ax.text(0.33, 0.66, "90° − δ2", fontsize=13, color=BLUE, ha="left")
ax.text(0.02, -0.07, "θ", fontsize=15, color=RED, ha="center")
ax.text(0.0, 0.70, "Δα", fontsize=13, ha="center")
ax.text(0.0, -0.75, "celestial equator (dotted)", fontsize=12, color=GREY, ha="center")
bare(ax)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.1, 1.15)
save(fig)
