"""Model light curves of a Mira-like star whose effective temperature swings sinusoidally between
2600 K and 3200 K at fixed radius: blackbody brightness changes in the V band (0.55 micron) and
the K band (2.2 micron), in magnitudes. Used by
content/stellar-astronomy/variable-stars/mira-and-long-period-variables.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

h, c, k = 6.626e-34, 2.998e8, 1.381e-23
phase = np.linspace(0, 2, 61)
T = 2900 + 300 * np.cos(2 * np.pi * phase)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for lam, name, col, ls in ((0.55e-6, "V band, 0.55 micron", BLUE, "-"), (2.2e-6, "K band, 2.2 micron", RED, "--")):
    B = 1 / (np.exp(h * c / (lam * k * T)) - 1)
    m = -2.5 * np.log10(B / B.max())
    ax.plot(phase, m, color=col, ls=ls, lw=2, label=name)
ax.invert_yaxis()
ax.set_xlabel("phase (cycles)")
ax.set_ylabel("magnitude below maximum")
ax.set_xticks([0, 0.5, 1, 1.5, 2])
ax.set_yticks([0, 0.5, 1, 1.5, 2])
ax.legend(loc="lower center", fontsize=12, frameon=False, ncol=2, bbox_to_anchor=(0.5, -0.02))
ax.set_ylim(2.6, -0.1)
save(fig)
