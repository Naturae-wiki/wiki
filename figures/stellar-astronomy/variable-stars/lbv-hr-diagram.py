"""Upper HR diagram showing where luminous blue variables live: the S Doradus instability strip of
the hot state, from (log L, log Teff) = (6.2, 4.5) to (5.4, 4.1), the cool-state band at 7500 to
9000 K reached at nearly constant luminosity, and the upper luminosity limit of red supergiants near
log L = 5.5 (Levesque, Lamers and de Koter 2025, arXiv:2502.09504). Used by the page
stellar-astronomy/variable-stars/luminous-blue-variables."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

fig, ax = plt.subplots(figsize=(6.6, 4.4))
# S Dor strip (hot state), drawn with a small width
x = np.array([4.5, 4.1]); y = np.array([6.2, 5.4])
ax.fill_between(x, y - 0.07, y + 0.07, color=BLUE, alpha=0.35, lw=0)
ax.plot(x, y, color=BLUE, lw=2)
ax.text(4.42, 6.42, "S Dor strip\n(hot state)", fontsize=12, color=BLUE, ha="center")
# cool state band
ax.axvspan(np.log10(7500), np.log10(9000), color=OCHRE, alpha=0.3, lw=0)
ax.text(3.915, 5.0, "cool state\n7500-9000 K", fontsize=12, ha="center", color=INK)
# constant-luminosity excursions
for yy in (6.0, 5.6):
    xh = 4.5 - (6.2 - yy) * 0.5
    arrow(ax, (xh - 0.03, yy), (np.log10(8500) - xh + 0.06, 0), color=RED, lw=1.8)
ax.text(4.12, 6.06, "S Dor variation", fontsize=12, color=RED)
# red supergiant ceiling
ax.plot([3.75, 3.5], [5.5, 5.5], color=INK, lw=2, ls="--")
ax.text(3.625, 5.62, "few red supergiants\nabove log L = 5.5", fontsize=12, ha="center")
ax.set_xlim(4.7, 3.45)
ax.set_ylim(4.8, 6.8)
ax.set_xticks([4.6, 4.4, 4.2, 4.0, 3.8, 3.6])
ax.set_yticks([5.0, 5.5, 6.0, 6.5])
ax.set_xlabel("log effective temperature (K)")
ax.set_ylabel("log luminosity (solar units)")
save(fig)
