"""CCD image reduction along one simulated row of 80 pixels: the raw counts (bias offset, pixel-to-pixel
and vignetting sensitivity, a star and a cosmic-ray hit), after subtracting the master bias, and after
dividing by the master flat and replacing the cosmic ray, when the sky is flat and the star stands out.
Illustrative numbers. Used by content/observational-astronomy/data-and-surveys/ccd-image-reduction.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"
rng = np.random.default_rng(3)
x = np.arange(80)
flat = (1 - 0.25 * ((x - 40) / 40) ** 2) * (1 + 0.03 * rng.standard_normal(80))
sky, bias = 400.0, 2000.0
star = 3000 * np.exp(-0.5 * ((x - 30) / 1.5) ** 2)
true = sky + star
raw = true * flat + bias + rng.normal(0, 5, 80)
cr = 62
raw[cr] += 2500
sub = raw - bias
cal = sub / flat
cal[cr] = np.median(cal[cr - 3:cr + 4])
fig, axs = plt.subplots(3, 1, figsize=(7, 6.2), sharex=True)
for ax, y, t, c in [(axs[0], raw, "raw frame (bias + flat × signal)", INK),
                    (axs[1], sub, "after subtracting the master bias", BLUE),
                    (axs[2], cal, "after dividing by the flat, cosmic ray replaced", GREEN)]:
    ax.step(x, y, where="mid", color=c, lw=1.2)
    top = 6400 if ax is axs[0] else 3900
    ax.set_ylim(0, top)
    ax.text(79, top * 0.9, t, ha="right", fontsize=12)
    ax.set_ylabel("electrons")
    ax.set_yticks([0, 2000, 4000, 6000] if ax is axs[0] else [0, 1000, 2000, 3000])
axs[0].text(cr + 2.5, 4300, "cosmic\nray", fontsize=12, color=RED, va="center")
axs[0].text(4, 1300, "bias level 2000", fontsize=12, color=INK)
axs[1].text(36, 1150, "vignetting dims the ends", fontsize=12)
axs[2].text(42, 700, "flat sky at 400 e⁻", fontsize=12)
axs[2].set_xlabel("pixel along a row")
axs[2].set_xticks([0, 20, 40, 60, 80])
fig.tight_layout()
save(fig)
