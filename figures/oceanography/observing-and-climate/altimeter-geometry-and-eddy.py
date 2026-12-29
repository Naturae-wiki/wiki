"""Geometry of an altimeter measurement (schematic) and section of a Gaussian eddy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.7))
x = np.linspace(0, 10, 60)
ell = 0 * x + 0.6
geoid = 1.9 + 0.55 * np.sin(0.75 * x - 0.6)
sea = geoid + 0.75 * np.exp(-(x - 5.6)**2 / 3)
a.plot(x, ell, color=INK, ls="--", lw=1.3)
a.plot(x, geoid, color=OCHRE, lw=1.8)
a.plot(x, sea, color=BLUE, lw=2.4)
xs = 5.6
g0, s0 = np.interp(xs, x, geoid), np.interp(xs, x, sea)
dbl = lambda X, y0, y1, c: a.annotate("", (X, y1), (X, y0), arrowprops=dict(arrowstyle="<->", color=c, lw=1.5, shrinkA=0, shrinkB=0))
a.add_patch(plt.Rectangle((xs - 0.35, 7.2), 0.7, 0.5, fc=INK))
a.add_patch(plt.Rectangle((xs - 1.5, 7.33), 1.0, 0.24, fc=BLUE))
a.add_patch(plt.Rectangle((xs + 0.5, 7.33), 1.0, 0.24, fc=BLUE))
dbl(xs, s0, 7.2, RED)
a.text(xs + 0.25, 5.0, "R", color=RED)
a.plot([2.2, xs - 1.5], [7.45, 7.45], color=INK, lw=0.7, ls=":")
dbl(2.2, 0.6, 7.45, INK)
a.text(1.6, 5.0, "H")
dbl(xs, 0.6, g0, OCHRE)
a.text(xs + 0.25, 1.05, "N", color=OCHRE)
dbl(8.0, 0.6, np.interp(8.0, x, sea), BLUE)
a.text(8.2, 0.85, "h", color=BLUE)
a.annotate("$\\eta$", (xs, (g0 + s0) / 2), (4.0, 3.3), color=BLUE, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.text(0, 0.1, "ellipsoid", va="center")
a.text(0, 2.55, "geoid", color=OCHRE)
a.text(7.0, 3.3, "sea surface", color=BLUE)
a.set_xlim(-0.2, 10.3); a.set_ylim(-0.3, 8.1); a.axis("off")
a.text(0, 1.0, "(a)", transform=a.transAxes, va="bottom")

g, f, A, L = 9.81, 8.37e-5, 0.2, 80e3
r = np.linspace(-300e3, 300e3, 121)
eta = A * np.exp(-r**2 / 2 / L**2)
v = -g / f * r / L**2 * eta
b.plot(r / 1e3, 100 * eta, color=BLUE, label="sea level (cm)")
b.plot(r / 1e3, 100 * v, color=RED, ls="--", label="current (cm/s)")
b.axhline(0, color=INK, lw=0.7)
b.set_xlabel("distance eastwards (km)")
b.set_ylim(-22, 34)
b.legend(loc="upper right", frameon=False, ncol=1)
b.text(0, 1.03, "(b)", transform=b.transAxes, va="bottom")
fig.tight_layout()
save(fig)
