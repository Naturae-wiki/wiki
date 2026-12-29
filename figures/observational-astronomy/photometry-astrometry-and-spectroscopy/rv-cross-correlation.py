"""Cross-correlation of a synthetic absorption spectrum (Gaussian lines of 3 km/s width) with a binary
line mask, for a star shifted by +2.0 km/s: the cross-correlation function dips at the star's velocity.
Used by content/observational-astronomy/photometry-astrometry-and-spectroscopy/measuring-radial-velocities.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

rng = np.random.default_rng(1)
c = 299792.458
lam = np.linspace(500.0, 501.0, 4000)
lines = np.sort(rng.uniform(500.02, 500.98, 25))
depth = rng.uniform(0.2, 0.7, 25)
def spec(v):
    s = np.ones_like(lam)
    for l0, dpt in zip(lines * (1 + v / c), depth):
        s -= dpt * np.exp(-0.5 * ((lam - l0) / (l0 * 3.0 / c)) ** 2)
    return s
obs = spec(2.0)
vs = np.linspace(-15, 15, 61)
ccf = [np.mean([np.interp(l * (1 + v / c), lam, obs) for l in lines]) for v in vs]
fig, ax = plt.subplots(figsize=(6.0, 3.4))
ax.plot(vs, ccf, color=BLUE, marker="o", ms=3, lw=1.5)
ax.axvline(2.0, color=RED, ls="--", lw=1.2)
ax.text(3.0, 0.95, "true velocity +2.0 km/s", color=RED, fontsize=12)
ax.set_xlabel("trial velocity (km/s)"); ax.set_ylabel("mean flux under mask")
ax.set_xticks([-15, -10, -5, 0, 5, 10, 15]); ax.set_yticks([0.6, 0.8, 1.0])
save(fig)
