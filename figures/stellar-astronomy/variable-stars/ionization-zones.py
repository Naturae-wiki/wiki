"""Ionized fraction of hydrogen (H to H+) and of singly ionized helium (He+ to He++) against
temperature, from the Saha equation at an assumed electron density of 1e22 per cubic metre, the
order of magnitude of a pulsating star's envelope. The steep parts are the partial ionization
zones that drive the kappa mechanism. Used by the page
stellar-astronomy/variable-stars/stellar-pulsation-and-the-kappa-mechanism."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, BLUE, RED, save

h, k, me, eV, ne = 6.62607015e-34, 1.380649e-23, 9.1093837e-31, 1.602176634e-19, 1e22
T = np.logspace(np.log10(5e3), np.log10(1.2e5), 60)
S = lambda chi: (2 * np.pi * me * k * T / h**2) ** 1.5 * np.exp(-chi * eV / (k * T))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for chi, col, ls, lab, xt in [(13.598, BLUE, "-", "H to H+", 8.3e3), (54.418, RED, "--", "He+ to He++", 6.2e4)]:
    x = S(chi) / (S(chi) + ne)
    ax.plot(T, x, color=col, ls=ls, lw=2.5)
    ax.text(xt, 0.5, lab, fontsize=12, color=col, ha="right" if xt < 2e4 else "left")
ax.set_xscale("log")
ax.set_xticks([1e4, 2e4, 5e4, 1e5])
ax.set_xticklabels(["10 000", "20 000", "50 000", "100 000"])
ax.minorticks_off()
ax.set_yticks([0, 0.5, 1])
ax.set_xlabel("temperature (K)")
ax.set_ylabel("fraction ionized")
save(fig)
