"""Surface brightness profiles of galaxies.

Left: Sersic profiles with n = 1, 2 and 4 that share the same half-light radius R_e and the same
surface brightness there; b_n is solved numerically from the half-light condition. Right: the
bulge-disc model of the page's worked example (V band): exponential disc with central surface
brightness 21.0 and scale length 4 kpc, plus an R^(1/4) bulge with 20.5 at R_e = 1 kpc.
Used by content/extragalactic-astronomy/galaxy-types/surface-brightness-profiles.md.
"""
import sys
from math import exp, factorial, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save


def b_n(n):
    """Solve exp(-b) * sum_{k<2n} b^k/k! = 1/2 by bisection (integer n)."""
    lo, hi = 0.0, 30.0
    for _ in range(80):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if exp(-b) * sum(b**k / factorial(k) for k in range(2 * n)) > 0.5 else (lo, b)
    return b


K = 2.5 / log(10)
plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small


def sersic(x, n):
    return K * b_n(n) * (x ** (1 / n) - 1)


fig, (a, c) = plt.subplots(1, 2, figsize=(8.2, 3.9))
x = np.concatenate([np.geomspace(0.002, 0.3, 14), np.linspace(0.4, 5, 24)])
for n, col, ls in ((1, BLUE, "--"), (2, GREEN, ":"), (4, RED, "-")):
    a.plot(x, sersic(x, n), color=col, ls=ls)
a.plot([1], [0], "o", color=INK, ms=5)
a.text(1.12, -0.55, "same at Re")
a.text(3.4, 5.7, "n = 1", color=BLUE, ha="right")
a.text(4.3, 5.55, "2", color=GREEN)
a.text(4.35, 3.25, "4", color=RED)
a.text(0.22, -4.6, "n = 4 is brightest\nin the centre", color=RED)
a.set(xlim=(0, 5), ylim=(7, -6.5), xticks=range(0, 6), yticks=[-6, -3, 0, 3, 6],
      xlabel="radius / half-light radius", ylabel="magnitudes fainter than at Re")

r = np.concatenate([np.geomspace(0.02, 1, 14), np.linspace(1.4, 20, 26)])
disc, bulge = 21.0 + K * r / 4, 20.5 + sersic(r, 4)
total = -2.5 * np.log10(10 ** (-0.4 * disc) + 10 ** (-0.4 * bulge))
c.plot(r, disc, color=BLUE, ls="--")
c.plot(r, bulge, color=RED, ls=":")
c.plot(r, total, color=INK)
c.text(4.4, 21.2, "total")
c.text(11.2, 25.0, "disc (n = 1)", color=BLUE, ha="right")
c.text(7.4, 26.9, "bulge (n = 4)", color=RED, ha="right")
c.set(xlim=(0, 20), ylim=(28, 16), xticks=range(0, 21, 5), yticks=range(16, 29, 4),
      xlabel="radius (kpc)", ylabel="V magnitudes per square arcsecond")
fig.tight_layout()
save(fig)
