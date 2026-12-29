"""Seeing disc against diffraction limit, as functions of wavelength.

Computed curves: seeing FWHM = 0.98 lambda / r0 with r0 scaling as lambda^(6/5), for r0 = 10 cm
and 20 cm at 500 nm, and the Airy radius 1.22 lambda / D for telescopes of 1 m and 8 m aperture.
Where a seeing curve lies above a diffraction line, turbulence and not the mirror sets the image size.
Used by content/observational-astronomy/telescopes-and-detectors/astronomical-seeing.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

AS = 206265.0
lam = np.geomspace(0.4e-6, 2.5e-6, 12)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for r0, ls, lab in ((0.10, "-", "seeing, r0 = 10 cm at 500 nm"), (0.20, "--", "seeing, r0 = 20 cm at 500 nm")):
    r = r0 * (lam / 0.5e-6) ** 1.2
    ax.plot(lam * 1e6, 0.98 * lam / r * AS, ls, color=RED, lw=2)
    ax.text(0.42, 0.98 * 0.42e-6 / (r0 * 0.84 ** 1.2) * AS * 1.25, lab, fontsize=11, color=RED)
for D, ls in ((1.0, "-"), (8.0, "--")):
    ax.plot(lam * 1e6, 1.22 * lam / D * AS, ls, color=BLUE, lw=2)
    ax.text(0.75, 1.22 * 0.75e-6 / D * AS * 0.55, f"diffraction limit, D = {D:.0f} m", fontsize=11, color=BLUE)
ax.set_xscale("log"); ax.set_yscale("log")
ax.minorticks_off()
ax.set_xticks([0.5, 1, 2]); ax.set_xticklabels(["0.5", "1", "2"])
ax.set_yticks([0.01, 0.1, 1]); ax.set_yticklabels(["0.01", "0.1", "1"])
ax.set_xlim(0.4, 2.5); ax.set_ylim(0.008, 2)
ax.set_xlabel("wavelength (micrometres)"); ax.set_ylabel("image size (arcseconds)")
save(fig)
