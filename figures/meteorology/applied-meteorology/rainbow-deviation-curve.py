"""Angle from the antisolar point of light leaving a spherical water drop, against impact parameter.

Computed with geometrical optics for n = 1.333 (yellow light) and n = 1.331 / 1.343 (red / violet):
one internal reflection (primary bow) and two internal reflections (secondary bow). The primary curve
has a maximum near 42 degrees and the secondary a minimum near 51 degrees; rays pile up at these
stationary angles, and no once- or twice-reflected light reaches the gap between them (Alexander's band).
Used by content/meteorology/applied-meteorology/rainbows.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

i = np.linspace(0, np.pi / 2, 40)
b = np.sin(i)


def angle(n, k):
    r = np.arcsin(b / n)
    D = np.degrees(k * np.pi + 2 * i - 2 * (k + 1) * r)
    return 180 - D if k == 1 else D - 180


fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.axhspan(42.1, 50.9, color="#e9e5df", zorder=0)
ax.text(0.03, 46.5, "Alexander's dark band", fontsize=12, color=INK, va="center")
for n, c, ls, lab in ((1.331, RED, "-", "red, n = 1.331"), (1.343, BLUE, "--", "violet, n = 1.343")):
    ax.plot(b, angle(n, 1), color=c, ls=ls, lw=1.8, label=lab)
    ax.plot(b, angle(n, 2), color=c, ls=ls, lw=1.8)
ax.text(0.45, 8, "primary (one reflection)", fontsize=12, color=INK)
ax.text(0.03, 64, "secondary (two reflections)", fontsize=12, color=INK)
ax.set_xlim(0, 1)
ax.set_ylim(0, 90)
ax.set_xticks([0, 0.5, 0.86, 1])
ax.set_yticks([0, 42, 51, 90])
ax.set_xlabel("impact parameter b / a")
ax.set_ylabel("angle from antisolar point (degrees)")
ax.legend(loc="upper left", fontsize=12, frameon=False)
save(fig)
