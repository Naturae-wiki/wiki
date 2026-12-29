"""Atmospheric boundary layer. Left: idealised potential temperature in the afternoon and before dawn
(numbers of the worked example: 1200 m mixed layer; 200 m stable layer cooled by 9.6 K at the ground).
Right: mean wind below 50 m from the Kansas universal functions, z0 = 0.03 m, 5 m/s at 10 m.
Used by content/meteorology/atmosphere/atmospheric-boundary-layer.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

KAPPA, Z0 = 0.41, 0.03


def wind(L):
    """Height and mean wind, integrating du/dz = u*/(kappa z) phi(z/L), scaled to 5 m/s at 10 m."""
    z = np.geomspace(Z0, 50, 1500)
    phi = (1 - 15 * z / L) ** -0.25 if L < 0 else 1 + 4.7 * z / L
    f = phi / z
    u = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(z))])
    u *= 5 / np.interp(10, z, u)
    zz = np.concatenate([[0.03, 0.1, 0.3, 0.7], [1.2, 2, 3.2, 5, 7.5], np.linspace(10, 50, 9)])
    return zz, np.interp(zz, z, u)


fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.3), gridspec_kw={"width_ratios": [1.25, 1]})
top = 1600
free = lambda z: 301.5 + 0.005 * (z - 1300)
a.plot([302, 300.4, 300, 300, 301.5, free(top)], [0, 50, 120, 1200, 1300, top], color=RED)
a.plot([290.4, 300], [0, 200], color=BLUE, ls=(0, (5, 2)))
a.plot([300.18, 300.18], [200, 1190], color=BLUE, ls=(0, (5, 2)))
a.set(xlim=(289, 309), ylim=(0, top), xlabel="potential temperature (K)", ylabel="height (m)",
      xticks=[290, 295, 300, 305], yticks=[0, 400, 800, 1200])
a.text(303.2, 1235, "capping\ninversion", va="center")
a.text(302.2, 640, "mixed layer\n(day, solid)", color=RED, va="center")
a.text(299.4, 700, "residual layer\n(dawn, dashed)", color=BLUE, ha="right", va="center")
a.text(290, 210, "stable layer", color=BLUE)
a.text(299.6, 1480, "free atmosphere", ha="right", va="center")
for L, c, ls, lab, y in ((-50, RED, "-", "unstable", 47), (1e9, INK, (0, (1, 1.2)), "neutral", 51.5),
                         (50, BLUE, (0, (5, 2)), "stable", 40)):
    z, u = wind(L)
    b.plot(u, z, color=c, ls=ls)
    x = np.interp(y, z, u)
    if lab == "unstable":
        b.text(x - 0.25, y, lab, color=c, ha="right", va="center")
    else:
        b.text(x + (0.25 if L < 100 else 0), y, lab, color=c, va="center", ha="left" if L < 100 else "center")
b.plot([5], [10], "o", color=INK)
b.set(xlim=(0, 10), ylim=(0, 50), xlabel="mean wind speed (m/s)", ylabel="height (m)",
      xticks=[0, 5, 10], yticks=[0, 10, 30, 50])
fig.tight_layout(w_pad=2)
save(fig)
