"""Kepler's third law for binary stars: orbital period against semi-major axis for total
masses of 0.5, 2 and 20 solar masses, with the separations where stars of about the Sun's
size touch, the typical range of spectroscopic binaries (days to months, under 1 AU) and the
outer orbit of Proxima Centauri (period over 500,000 years, total mass assumed 2 solar masses).
Used by stellar-astronomy/binary-stars-and-stellar-parameters/binary-and-multiple-star-systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

a = np.array([0.003, 3e4])  # AU; straight lines on log axes
fig, ax = plt.subplots(figsize=(6.4, 4.3))
for M, ls, c in [(0.5, ":", GREEN), (2, "-", INK), (20, "--", BLUE)]:
    ax.plot(a, np.sqrt(a**3 / M), ls=ls, color=c, lw=1.6, label=f"{M:g} solar masses")
ax.axvspan(0.003, 0.0093, color="0.85", lw=0)
ax.text(0.0034, 3e3, "too close for two\nSun-sized stars", fontsize=12, rotation=90, va="center")
ax.add_patch(plt.Rectangle((0.03, 3 / 365), 0.97, 0.25 - 3 / 365, fill=False, ec=RED, lw=1.5, hatch="//"))
ax.text(1.4, 0.02, "typical\nspectroscopic\nbinaries", fontsize=12, color=RED, va="center")
aP = (2 * 5e5**2) ** (1 / 3)
ax.plot([aP], [5e5], "s", color=RED, ms=7)
ax.text(aP / 1.6, 5e5, "Proxima Centauri", fontsize=12, ha="right", va="center")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.003, 3e4); ax.set_ylim(1e-3, 1e7)
ax.set_xticks([0.01, 1, 100, 1e4]); ax.set_xticklabels(["0.01", "1", "100", "10 000"])
ax.set_yticks([1e-3, 1, 1e3, 1e6]); ax.set_yticklabels(["0.001", "1", "1000", "1 000 000"])
ax.minorticks_off()
ax.set_xlabel("semi-major axis (AU)"); ax.set_ylabel("period (years)")
ax.legend(fontsize=11, loc="lower right", frameon=False)
fig.tight_layout()
save(fig)
