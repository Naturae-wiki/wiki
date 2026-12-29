"""B-V colour and visual mass-to-light ratio against age for the toy stellar population of the page
extragalactic-astronomy/galaxy-types/stellar-population-synthesis: a single burst and a constant star
formation rate. Same assumptions as the code on the page (Salpeter IMF, power-law main sequence,
blackbody stars, one giant temperature)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save


def band(T, lam):
    x = 1.4388e-2 / (lam * T)
    return 1 / (np.expm1(x) * T**4)


def ssp(t):
    m = np.geomspace(0.1, min(100, (t / 10) ** -0.4), 2000)
    phi = m**-2.35 * 0.35 / (0.1**-0.35 - 100**-0.35)
    giants = phi[-1] * 0.4 * m[-1] / t * 25
    return np.array([(np.trapezoid(phi * m**3.5 * band(5772 * m**0.475, lam), m)
                      + giants * band(4300, lam)) / band(5772, lam) for lam in (440e-9, 550e-9)])


def constant(t):
    a = np.geomspace(1e-3, t, 150)
    s = np.array([ssp(x) for x in a])
    return (np.trapezoid(s, a, axis=0) + s[0] * 1e-3) / t


ages = np.geomspace(0.01, 13, 28)
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.9))
for f, c, ls in ((ssp, RED, "-"), (constant, BLUE, "--")):
    s = np.array([f(t) for t in ages])
    axs[0].plot(ages, 0.65 - 2.5 * np.log10(s[:, 0] / s[:, 1]), color=c, ls=ls)
    axs[1].plot(ages, 1 / s[:, 1], color=c, ls=ls)
for ax in axs:
    ax.set_xscale("log")
    ax.set_xticks([0.01, 0.1, 1, 10], ["0.01", "0.1", "1", "10"])
    ax.minorticks_off()
    ax.set_xlabel("age (Gyr)")
axs[0].set_ylabel("B − V (mag)")
axs[0].set_ylim(0, 1.1)
axs[0].text(0.25, 0.62, "single burst", color=RED, ha="right", fontsize=11)
axs[0].text(0.9, 0.17, "constant star\nformation", color=BLUE, fontsize=11)
axs[1].set_yscale("log")
axs[1].set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
axs[1].minorticks_off()
axs[1].set_ylabel("mass formed / V light (solar units)")
axs[1].text(0.5, 1.7, "single burst", color=RED, ha="right", fontsize=11)
axs[1].text(0.8, 0.17, "constant star\nformation", color=BLUE, fontsize=11)
fig.tight_layout(w_pad=2)
save(fig)
