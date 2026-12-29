"""Temperature sensitivity of black-body surface flux: d ln F_lambda / d ln T against wavelength for
stars of 4000, 6000 and 10000 K, computed from the Planck law. Infrared flux depends almost linearly on T,
blue and ultraviolet flux very steeply, while bolometric flux goes as T^4 (dashed line).
Used by content/stellar-astronomy/spectra-and-classification/effective-temperature-determination.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
lam = np.geomspace(0.3e-6, 5e-6, 22)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for T, col, ls, lx, ly in [(4000, RED, "-", 0.62, 7.6), (6000, OCHRE, "--", 0.34, 9.0), (10000, BLUE, ":", 0.62, 1.9)]:
    x = h * c / (lam * k * T)
    s = x * np.exp(x) / np.expm1(x)
    ax.plot(lam * 1e6, s, color=col, ls=ls, lw=2, label=f"{T} K")
ax.axhline(4, color=INK, ls="--", lw=1)
ax.text(2.2, 4.25, "bolometric flux: exponent 4", fontsize=12)
ax.axhline(1, color=INK, ls=":", lw=1)
ax.text(1.6, 0.35, "Rayleigh-Jeans limit: exponent 1", fontsize=12)
ax.legend(loc="upper right", fontsize=12, frameon=False)
ax.set_xscale("log")
ax.set_xticks([0.3, 0.5, 1, 2, 5])
ax.minorticks_off()
ax.set_xticklabels(["0.3", "0.5", "1", "2", "5"])
ax.set_yticks([0, 2, 4, 6, 8, 10, 12])
ax.set_ylim(0, 13)
ax.set_xlabel("wavelength (micrometres)")
ax.set_ylabel("d ln F / d ln T")
save(fig)
