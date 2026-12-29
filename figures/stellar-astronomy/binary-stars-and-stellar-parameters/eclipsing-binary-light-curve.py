"""Light curve of the illustrative eclipsing binary worked on the page eclipsing-binaries: circular
edge-on orbit, P = 4 d, relative speed 200 km/s, uniform discs of 2.0 and 1.0 solar radii giving
60 and 40 percent of the light. Left: whole orbit; right: the primary eclipse with contacts 1 to 4.
Used by stellar-astronomy/binary-stars-and-stellar-parameters/eclipsing-binaries."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

Rsun = 6.957e8
P, v = 4 * 86400.0, 2.0e5
a = v * P / (2 * np.pi)
RL, Rs, LL, Ls = 2.0 * Rsun, 1.0 * Rsun, 0.60, 0.40


def overlap(d, r1, r2):
    """Area common to two discs of radii r1 >= r2 whose centres are d apart."""
    d = np.asarray(d, float)
    out = np.where(d <= r1 - r2, np.pi * r2**2, 0.0)
    m = (d > r1 - r2) & (d < r1 + r2)
    dm = d[m]
    c1 = np.clip((dm**2 + r1**2 - r2**2) / (2 * dm * r1), -1, 1)
    c2 = np.clip((dm**2 + r2**2 - r1**2) / (2 * dm * r2), -1, 1)
    out[m] = r1**2 * np.arccos(c1) + r2**2 * np.arccos(c2) - 0.5 * np.sqrt(
        np.clip((-dm + r1 + r2) * (dm + r1 - r2) * (dm - r1 + r2) * (dm + r1 + r2), 0, None))
    return out


def flux(phase):
    ph = 2 * np.pi * phase
    d = a * np.abs(np.sin(ph))          # projected separation, edge-on circular orbit
    A = overlap(d, RL, Rs)
    behind = np.cos(ph) > 0             # phase 0: small star behind the large one
    return np.where(behind, 1 - Ls * A / (np.pi * Rs**2), 1 - LL * A / (np.pi * RL**2))


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.4), gridspec_kw=dict(width_ratios=[1.3, 1]))
ph = np.linspace(-0.25, 0.75, 801)
ax1.plot(ph, flux(ph), color=BLUE, lw=1.8)
ax1.set_xlabel("orbital phase"); ax1.set_ylabel("relative flux")
ax1.set_xticks([0, 0.5]); ax1.set_yticks([0.6, 0.85, 1.0]); ax1.set_ylim(0.5, 1.08)
ax1.text(0.05, 0.6, "primary: small\nstar hidden", fontsize=12, va="center")
ax1.text(0.5, 0.74, "secondary: small\nstar in front", fontsize=12, ha="center", va="center")
hours = np.linspace(-4, 4, 401)
f = flux(hours * 3600 / P)
ax2.plot(hours, f, color=BLUE, lw=1.8)
d14, d23 = (RL + Rs) / v / 3600, (RL - Rs) / v / 3600
for t, lab in [(-d14, "1"), (-d23, "2"), (d23, "3"), (d14, "4")]:
    ax2.axvline(t, color=INK, lw=0.8, ls=":")
    ax2.text(t, 1.04, lab, fontsize=12, ha="center")
ax2.set_xlabel("time from mid-eclipse (h)"); ax2.set_xticks([-4, -2, 0, 2, 4])
ax2.set_yticks([0.6, 1.0]); ax2.set_ylim(0.5, 1.08)
save(fig)
