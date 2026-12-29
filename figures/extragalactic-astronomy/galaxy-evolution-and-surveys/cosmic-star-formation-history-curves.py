"""Left: star formation rate density against cosmic time, the double power law fitted to ultraviolet and
far-infrared data and the exponential decline fitted to 1.4 GHz radio data (Matthews et al. 2021, eqs 33 and 41,
both for a Salpeter IMF). Right: fraction of all stars formed so far, integrated here from the double power law.
Flat cosmology with H0 = 70 km/s/Mpc and matter density 0.3.
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-star-formation-history."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
H0 = 70 / 977.8  # per Gyr


def t(z):
    return 2 / (3 * H0 * 0.7**0.5) * np.arcsinh((0.7 / 0.3) ** 0.5 * (1 + z) ** -1.5)


def psi(z):
    return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.3))
z = np.expm1(np.linspace(0, np.log(9), 70))
a.semilogy(t(z), psi(z), color=RED)
T = np.array([5, 13.47])
a.semilogy(T, 10 ** (-0.0529 - 0.1373 * T), color=BLUE, ls="--")
a.text(3.6, 0.036, "ultraviolet +\nfar-infrared", color=RED, ha="center", va="center")
a.text(8.8, 0.10, "radio", color=BLUE)
zp = 2.9 * (2.7 / 2.9) ** (1 / 5.6) - 1
a.plot([t(zp)], [psi(zp)], "o", color=INK)
a.annotate("peak, z = 1.86", (t(zp), psi(zp)), (2.3, 0.25), arrowprops=dict(arrowstyle="-", color=INK, shrinkB=4))
a.set(ylim=(0.007, 0.4), ylabel="ψ  (solar masses / yr / Mpc³)")
a.set_yticks([0.01, 0.03, 0.1, 0.3], ["0.01", "0.03", "0.1", "0.3"])
a.minorticks_off()

zz = np.expm1(np.linspace(0, np.log(16), 4001))
tt, pp = t(zz), psi(zz)
i = np.concatenate([[0], np.cumsum((pp[1:] + pp[:-1]) / 2 * -np.diff(tt))])
f = 1 - i / i[-1]
b.plot(tt[::60], 100 * f[::60], color=RED)
for q, zq in ((25, "2.0"), (50, "1.3"), (75, "0.7")):
    x = np.interp(q / 100, f[::-1], tt[::-1])
    b.plot([0, x], [q, q], color=INK, lw=0.9, ls=":")
    b.plot([x], [q], "o", color=INK)
    b.text(x + 0.4, q - 3, f"{q}% by z = {zq}", va="center")
b.set(ylim=(0, 104), ylabel="stars formed so far (%)")
for ax in (a, b):
    ax.set(xlim=(0, 13.6), xlabel="time since the Big Bang (Gyr)", xticks=[0, 3, 6, 9, 12])
    top = ax.twiny()
    top.set(xlim=(0, 13.6), xlabel="redshift z")
    zs = [6, 3, 2, 1, 0.5, 0]
    top.set_xticks([float(t(np.array(v))) for v in zs], [str(v) for v in zs])
    top.spines["top"].set_visible(True)
fig.tight_layout(w_pad=2.5)
save(fig)
