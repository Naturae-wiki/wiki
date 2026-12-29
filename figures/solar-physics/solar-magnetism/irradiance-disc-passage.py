"""Change of the total solar irradiance while one active region crosses the disc, page
solar-physics/solar-magnetism/solar-irradiance-variation.

A region at the equator, on a Sun seen to rotate once in 27 days. mu = cos(longitude).
Spots: area 500 millionths of the hemisphere, contrast 0.30, limb darkening (3 mu + 2)/4.
Faculae: area 7000 millionths, relative excess 0.08 (1 - mu) + 0.01, an illustrative law
that only expresses that faculae are more visible towards the limb.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, OCHRE, save

t = np.linspace(-9, 9, 73)
mu = np.clip(np.cos(2 * np.pi * t / 27), 0, None)
limb = 2 * mu * (3 * mu + 2) / 4
spot = -500e-6 * 0.30 * limb * 1e2
fac = 7000e-6 * (0.08 * (1 - mu) + 0.01) * limb * 1e2
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.axhline(0, color=INK, lw=0.8)
ax.plot(t, spot, "--", color=INK, lw=1.6)
ax.plot(t, fac, ":", color=OCHRE, lw=2.4)
ax.plot(t, spot + fac, "-", color=RED, lw=2.4)
ax.text(0, -0.043, "spots", ha="center", fontsize=12)
ax.text(0, 0.027, "faculae", ha="center", color=OCHRE, fontsize=12)
ax.text(-1.9, -0.014, "sum", color=RED, fontsize=12, ha="right")
ax.set(xlim=(-9, 9), ylim=(-0.047, 0.042), xticks=[-6, -3, 0, 3, 6], yticks=[-0.04, -0.02, 0, 0.02],
       xlabel="days from the passage at the centre of the disc", ylabel="change of irradiance (%)")
print("min/max", (spot + fac).min(), (spot + fac).max(), "mean/27d", np.trapezoid(spot, t) / 27, np.trapezoid(fac, t) / 27, spot.min())
save(fig)
