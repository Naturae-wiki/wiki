"""Model absorption line of the same strength at line centre in a dwarf (high photospheric pressure,
strong collisional damping) and a supergiant (low pressure, weak damping): Voigt profiles with
illustrative damping widths, line depth 1 - exp(-tau). Shows why lines in luminous stars are narrower.
Used by content/stellar-astronomy/spectra-and-classification/luminosity-classes-and-the-mk-system.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
from scipy.special import voigt_profile

x = np.linspace(-0.6, 0.6, 121)          # offset from line centre in nm
sig = 0.012                                # Doppler (thermal) width in nm, same for both
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for gam, col, ls, lab in [(0.03, RED, "-", "dwarf, class V: strong pressure broadening"),
                          (0.002, BLUE, "--", "supergiant, class I: weak pressure broadening")]:
    tau = 3.0 * voigt_profile(x, sig, gam) / voigt_profile(0, sig, 0.002)
    ax.plot(x, np.exp(-tau), color=col, ls=ls, lw=2, label=lab)
ax.set_ylim(0, 1.35)
ax.set_yticks([0, 0.5, 1])
ax.set_xticks([-0.6, -0.3, 0, 0.3, 0.6])
ax.set_xlabel("distance from line centre (nm)")
ax.set_ylabel("relative flux")
ax.legend(loc="upper center", fontsize=11, frameon=False)
save(fig)
