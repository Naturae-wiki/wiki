import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save


def sigma0(S, t):
    """International equation of state 1980 at the sea surface, minus 1000."""
    return (-0.157406 + 6.793952e-2 * t - 9.09529e-3 * t**2 + 1.001685e-4 * t**3 - 1.120083e-6 * t**4
            + 6.536332e-9 * t**5
            + (8.24493e-1 - 4.0899e-3 * t + 7.6438e-5 * t**2 - 8.2467e-7 * t**3 + 5.3875e-9 * t**4) * S
            + (-5.72466e-3 + 1.0227e-4 * t - 1.6546e-6 * t**2) * S**1.5 + 4.8314e-4 * S**2)


fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.6))
S, T = np.meshgrid(np.linspace(33.8, 35.6, 25), np.linspace(-2, 12, 29))
c = a.contour(S, T, sigma0(S, T), levels=np.arange(26, 28.6, 0.5), colors=INK, linewidths=0.8)
a.clabel(c, fmt="%.1f", fontsize=9)
k = 35 / 35.165  # absolute to practical salinity
for (s0, s1, t0, t1), col in (((34.2, 34.4, 3, 7), GREEN), ((34.9, 35.0, 2, 3.5), RED),
                              ((34.6 * k, 35.0 * k, -0.8, 2), BLUE)):
    a.fill([s0, s1, s1, s0], [t0, t0, t1, t1], fc=col, ec=col, alpha=0.45)
box = dict(fc="white", ec="none", pad=1)
a.text(34.17, 5, "AAIW", color=GREEN, ha="right", va="center", bbox=box)
a.text(35.04, 2.6, "NADW", color=RED, va="center", bbox=box)
a.text(34.64, -1.5, "AABW", color=BLUE, ha="center", va="center", bbox=box)
a.set_xlim(33.8, 35.6)
a.set_ylim(-2, 12)

P = dict(AAIW=(34.30, 4.0), NADW=(34.95, 3.0), AABW=(34.65, -0.5))
b.plot([34.30, 34.95], [4, 3], color=INK, lw=1)
b.plot([34.30, 34.65], [4, -0.5], color=INK, lw=1)
b.plot([34.95, 34.65], [3, -0.5], color=INK, lw=1, ls="--")
for n, col in (("AAIW", GREEN), ("NADW", RED), ("AABW", BLUE)):
    b.plot(*P[n], "o", color=col, ms=8)
b.text(34.27, 4.25, "AAIW", color=GREEN)
b.text(34.95, 3.25, "NADW", color=RED, ha="center")
b.text(34.68, -0.6, "AABW", color=BLUE, va="center")
b.plot(34.73, 2.15, "s", color=OCHRE, ms=8)
b.text(34.705, 2.15, "sample", color=OCHRE, ha="right", va="center")
b.set_xlim(34.2, 35.05)
b.set_ylim(-1.2, 4.8)
for ax in (a, b):
    ax.set_xlabel("practical salinity $S$")
    ax.set_ylabel("potential temperature $\\theta$ (°C)")
fig.tight_layout()
save(fig)
