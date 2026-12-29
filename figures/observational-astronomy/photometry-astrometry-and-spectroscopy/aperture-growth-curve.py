"""Aperture photometry of a star with a Gaussian point-spread function: the fraction of the flux inside
a circular aperture (growth curve) and the background-limited signal-to-noise ratio, relative to its
maximum, against aperture radius in units of the FWHM, with the PSF-fitting limit marked. Used by
content/observational-astronomy/photometry-astrometry-and-spectroscopy/aperture-and-psf-photometry.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"
fw = 2 * np.sqrt(2 * np.log(2))
u = np.linspace(0.05, 2.5, 60)          # radius / FWHM
r = u * fw                               # radius / sigma
f = 1 - np.exp(-r**2 / 2)
snr = f / r
snr /= snr.max()
psf = np.sqrt(1 / (4 * np.pi)) / np.sqrt(0.0648181)   # PSF fit relative to best aperture
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.plot(u, f, color=BLUE, lw=2)
ax.plot(u, snr, color=RED, lw=2, ls="--")
ax.axhline(psf, color=GREEN, lw=1.2, ls=":")
ax.axvline(0.673, color="#8a837c", lw=0.8)
ax.text(1.55, 0.93, "enclosed flux fraction", color=BLUE, fontsize=12)
ax.text(1.2, 0.30, "relative S/N, sky-limited", color=RED, fontsize=12)
ax.text(1.55, psf + 0.035, "PSF fitting, 1.11", color=GREEN, fontsize=12)
ax.text(0.70, 0.08, "best aperture\nr = 0.67 FWHM", fontsize=12)
ax.set_xlabel("aperture radius / FWHM")
ax.set_xlim(0, 2.5); ax.set_ylim(0, 1.18)
ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5]); ax.set_yticks([0, 0.5, 1])
fig.tight_layout()
save(fig)
