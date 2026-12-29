"""Photometric systems: Planck spectra of black bodies at 10 000 K, 5772 K and 4000 K, each scaled
to 1 at 540 nm, with the central wavelengths of the U, B and V filters (360, 420, 540 nm) marked.
The ratio of the curves at B and V is what the colour index B - V measures. Used by
observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, BLUE, RED, OCHRE, GREEN, save

h, c, k = 6.62607015e-34, 299792458.0, 1.380649e-23
lam = np.linspace(300, 1000, 36) * 1e-9
B = lambda l, T: 1 / l**5 / np.expm1(h * c / (l * k * T))

fig, ax = plt.subplots(figsize=(6.4, 3.8))
for T, col, ls, lab in [(10000, BLUE, "-", "10 000 K"), (5772, OCHRE, "--", "5772 K"), (4000, RED, ":", "4000 K")]:
    y = B(lam, T) / B(540e-9, T)
    ax.plot(lam * 1e9, y, color=col, ls=ls, lw=2, label=lab)
for name, l0 in [("U", 360), ("B", 420), ("V", 540)]:
    ax.axvspan(l0 - 15, l0 + 15, color="#e9e5df", zorder=0)
    ax.text(l0, 2.75, name, ha="center", fontsize=13, color=INK)
ax.set_xlabel("wavelength (nm)")
ax.set_ylabel("flux per unit wavelength, scaled")
ax.set_ylim(0, 3.0)
ax.set_xlim(300, 1000)
ax.set_yticks([0, 1, 2, 3])
ax.legend(loc="upper right", fontsize=12, frameon=False)
save(fig)
