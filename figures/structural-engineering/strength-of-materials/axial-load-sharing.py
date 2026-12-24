"""Steel rod inside an aluminium tube between rigid plates: setup and load sharing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.6), width_ratios=[1.15, 1])

# Left: longitudinal section. Lengths along the axis are compressed, diameters to scale (mm).
L = 110
for y0 in (15, -20):
    a.add_patch(plt.Rectangle((0, y0), L, 5, fc="#c9d8e3", ec=BLUE, hatch="///", lw=1))
a.add_patch(plt.Rectangle((0, -10), L, 20, fc="#e5cdc7", ec=RED, lw=1))
for x0 in (-6, L):
    a.add_patch(plt.Rectangle((x0, -27), 6, 54, fc="#8d8680", ec=INK, lw=1))
arrow(a, (-6, 0), (-26, 0)); arrow(a, (L + 6, 0), (26, 0))
a.text(-20, 5, "$P$", ha="center"); a.text(L + 20, 5, "$P$", ha="center")
a.text(L / 2, 0, "steel rod", ha="center", va="center", color=RED)
a.text(L / 2, 25, "aluminium tube", ha="center", color=BLUE)
a.text(L / 2, -37, "rigid plates at both ends", ha="center")
a.set_xlim(-36, L + 36); a.set_ylim(-44, 38); bare(a)

# Right: force against common elongation, L = 500 mm.
ks = 200 * np.pi / 4 * 20**2 / 500
ka = 70 * np.pi / 4 * (40**2 - 30**2) / 500
d = np.array([0, 0.6])
b.plot(d, (ks + ka) * d, color=INK, lw=2.2)
b.plot(d, ks * d, color=RED, lw=1.8, ls="--")
b.plot(d, ka * d, color=BLUE, lw=1.8, ls="-.")
dd = 100 / (ks + ka)
b.plot([dd, dd], [0, 100], color=INK, lw=0.8, ls=":")
b.plot([dd] * 3, [100, ks * dd, ka * dd], "o", color=INK, ms=4)
b.text(dd - 0.02, 103, "100", ha="right"); b.text(dd - 0.02, ks * dd + 3, "62", ha="right")
b.text(dd - 0.02, ka * dd + 3, "38", ha="right")
for k, s, c in ((ks + ka, "both", INK), (ks, "rod", RED), (ka, "tube", BLUE)):
    b.text(0.61, k * 0.6, s, color=c, va="center")
b.set_xlim(0, 0.72); b.set_ylim(0, 130)
b.set_xlabel("elongation (mm)"); b.set_ylabel("force (kN)")
fig.tight_layout()
save(fig)
