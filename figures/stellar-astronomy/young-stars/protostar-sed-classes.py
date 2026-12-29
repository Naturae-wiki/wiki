"""Model spectral energy distributions, lambda F_lambda against wavelength, built to illustrate
the four evolutionary classes of young stellar objects: a cold dusty envelope alone (Class 0),
a warm envelope reprocessing the light of star and disc (Class I), a 4000 K star plus a flat
disc with T proportional to r^(-3/4) (Class II, slope -4/3) and the bare star (Class III,
Rayleigh-Jeans slope -3). The components and their temperatures are illustrative, computed
from Planck functions in this script. Used by the page stellar-astronomy/young-stars/protostars."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
lam = np.geomspace(0.4e-6, 1.5e-3, 60)


def lfl(T, beta=0.0):
    """lambda B_lambda, with dust emissivity proportional to lambda^-beta beyond 100 micrometres."""
    x = h * c / (lam * k * T)
    em = np.minimum(1.0, (100e-6 / lam) ** beta)
    return em * 2 * h * c**2 / lam**4 / np.expm1(np.minimum(x, 700))


star = lfl(4000) / lfl(4000).max()
r = np.geomspace(1, 1000, 80)                      # disc radii in units of the inner radius
disc = sum(lfl(1400 * ri ** -0.75) * ri * np.gradient(r)[i] for i, ri in enumerate(r))
disc *= 0.25 / disc.max()
models = {"Class III": star,
          "Class II": star + disc,
          "Class I": 0.02 * star + 0.1 * disc + 1.5 * lfl(110, 1.5) / lfl(110, 1.5).max(),
          "Class 0": 1.0 * lfl(28, 1.5) / lfl(28, 1.5).max() + 1e-4 * lfl(200) / lfl(200).max()}
fig, axs = plt.subplots(2, 2, figsize=(8.4, 5.2), sharex=True)
order = ["Class 0", "Class I", "Class II", "Class III"]
for ax, name, col, ls in zip(axs.flat, order, (RED, OCHRE, GREEN, BLUE), (":", "-.", "--", "-")):
    y = models[name]
    ax.loglog(lam * 1e6, y / y.max(), color=col, ls=ls, lw=2)
    ax.set_title(name)
    ax.set_ylim(1e-4, 3)
    ax.set_xlim(0.4, 1500)
    ax.set_yticks([1e-4, 1e-2, 1])
    ax.set_yticklabels(["0.0001", "0.01", "1"])
    ax.minorticks_off()
for ax in axs[1]:
    ax.set_xticks([1, 10, 100, 1000])
    ax.set_xticklabels(["1", "10", "100", "1000"])
    ax.set_xlabel("wavelength (micrometres)")
fig.supylabel("power per log wavelength, relative", fontsize=12)
fig.tight_layout()
save(fig)
