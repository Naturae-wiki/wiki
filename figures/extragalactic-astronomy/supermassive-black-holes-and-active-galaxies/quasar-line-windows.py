"""Observed wavelength of four strong quasar emission lines as a function of redshift,
lambda_obs = (1 + z) lambda_rest, with the band reachable by optical spectrographs shaded.
Used by extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/quasars."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

lines = [("Lyman alpha 121.6 nm", 121.6, RED, "-"), ("C IV 154.9 nm", 154.9, BLUE, "--"),
         ("Mg II 279.8 nm", 279.8, GREEN, "-."), ("H beta 486.1 nm", 486.1, OCHRE, ":")]
z = np.linspace(0, 7, 15)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.axhspan(380, 900, color="#e9e5df", zorder=0)
ax.text(6.9, 425, "optical window 380 to 900 nm", ha="right", va="center", fontsize=12, color=INK)
for name, lam, c, ls in lines:
    ax.plot(z, (1 + z) * lam, color=c, ls=ls, lw=2)
pos = {121.6: (5.5, 620, "center", "Lyman alpha"), 154.9: (5.0, 1060, "right", "C IV"),
       279.8: (3.3, 1260, "right", "Mg II"), 486.1: (1.15, 1100, "right", "H beta")}
for name, lam, c, ls in lines:
    x, y, ha, short = pos[lam]
    ax.text(x, y, short, color=c, fontsize=13, ha=ha)
ax.set_xlim(0, 7); ax.set_ylim(0, 1500)
ax.set_xticks([0, 1, 2, 3, 4, 5, 6, 7]); ax.set_yticks([0, 500, 1000, 1500])
ax.set_xlabel("redshift z"); ax.set_ylabel("observed wavelength (nm)")
save(fig)
