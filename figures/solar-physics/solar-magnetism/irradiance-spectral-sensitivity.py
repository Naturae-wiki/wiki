"""Relative change of a black body at 5772 K at each wavelength, divided by the relative change of its
total emission, when its temperature changes slightly. Page
solar-physics/solar-magnetism/solar-irradiance-variation.

Exact ratio x / (4 (1 - exp(-x))) with x = hc / (lambda k T). Squares: approximate measured values for the
Sun on rotational time scales, as summarised by Kopp (2025): nearly 2 at 400 nm, 1 at 650 nm.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

l = np.linspace(200, 1600, 71)
x = 1.438777e7 / (l * 5772)
r = x / (4 * (1 - np.exp(-x)))
fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.axhline(1, color=INK, lw=0.9, ls="--")
ax.plot(l, r, color=RED, lw=2.2)
ax.plot([400, 650], [1.9, 1.0], "s", color=BLUE, ms=9, mfc="white", mew=1.8)
ax.text(480, 1.5, "black body at 5772 K", color=RED, fontsize=12)
ax.text(450, 1.88, "measured, rotation of the Sun", color=BLUE, fontsize=12)
ax.text(1580, 1.06, "same change as the total", ha="right", fontsize=12)
ax.set(xlim=(200, 1600), ylim=(0, 3.3), xticks=[200, 400, 800, 1200, 1600], yticks=[0, 1, 2, 3],
       xlabel="wavelength (nm)", ylabel="change relative to the total")
for w in (300, 400, 500, 650, 1000, 1600):
    y = 1.438777e7 / (w * 5772); print(w, y / (4 * (1 - np.exp(-y))), 625 / w)
save(fig)
