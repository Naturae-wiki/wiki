"""Signal-to-noise ratio against exposure time from the CCD equation for the page's illustrative
example (star 100 e/s, faint star 5 e/s, sky 20 e/s per pixel, dark 0.01 e/s per pixel, read
noise 5 e, 20 pixels), with the read-noise-limited (S/N proportional to t) and background-limited
(proportional to the square root of t) asymptotes of the faint star.
Used by observational-astronomy/telescopes-and-detectors/ccd-noise-and-signal-to-noise."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

sky, dark, rn, npix = 20.0, 0.01, 5.0, 20
t = np.logspace(-2, 4, 25)


def snr(rate):
    return rate * t / np.sqrt(rate * t + npix * (sky + dark) * t + npix * rn**2)


fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.loglog(t, snr(100), color=BLUE, lw=2)
ax.loglog(t, snr(5), color=RED, lw=2, ls="--")
ax.loglog(t, 5 * t / np.sqrt(npix * rn**2), color=INK, lw=1, ls=":")
ax.loglog(t, 5 * np.sqrt(t) / np.sqrt(5 + npix * (sky + dark)), color=INK, lw=1, ls=":")
ax.axhline(100, color=INK, lw=0.6)
ax.plot([501], [100], "o", color=BLUE, ms=6)
ax.text(330, 140, "S/N = 100 at t = 501 s", fontsize=11, ha="right")
ax.text(0.5, 3.0, "star, 100 e/s (solid)", fontsize=11, color=BLUE, ha="right")
ax.text(40, 0.25, "faint star, 5 e/s (dashed)", fontsize=11, color=RED, ha="left")
ax.text(2, 0.03, "steep dotted: read-noise limit, S/N ∝ t", fontsize=11, ha="left")
ax.text(1200, 1.3, "shallow dotted:\nsky limit, S/N ∝ √t", fontsize=11, ha="center")
ax.set_xlim(1e-2, 1e4)
ax.set_ylim(1e-2, 1e3)
ax.set_xlabel("exposure time t (s)")
ax.set_ylabel("signal-to-noise ratio")
ax.minorticks_off()
ax.set_xticks([1e-2, 1, 1e2, 1e4])
ax.set_yticks([1e-2, 1, 1e2])
save(fig)
