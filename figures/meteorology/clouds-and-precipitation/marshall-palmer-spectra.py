"""Raindrop size spectra of the Marshall-Palmer exponential distribution.

N(D) = N0 exp(-Lambda D) with N0 = 8000 per cubic metre per millimetre and
Lambda = 4.1 R^-0.21 per millimetre, for rain rates R of 1, 5 and 25 mm/h.
A logarithmic number axis turns each exponential into a straight line that pivots about
the common intercept N0: heavier rain has a shallower slope and more large drops.
Used by content/meteorology/clouds-and-precipitation/precipitation-processes.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

D = np.linspace(0, 6, 25)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
for R, c, ls, yl in [(1, BLUE, "-", 0), (5, GREEN, "--", 0), (25, RED, ":", 0)]:
    lam = 4.1 * R ** -0.21
    ax.semilogy(D, 8000 * np.exp(-lam * D), color=c, ls=ls, lw=2, label=f"R = {R} mm/h")
ax.legend(frameon=False, fontsize=12, loc="upper right")
ax.set_xlim(0, 6)
ax.set_ylim(1e-2, 2e4)
ax.set_xlabel("drop diameter D (mm)")
ax.set_ylabel("N(D) (m⁻³ mm⁻¹)")
ax.set_yticks([1e-2, 1, 1e2, 1e4])
save(fig)
