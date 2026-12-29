"""Carbon needed for a given carbon-isotope excursion, by isotopic mass balance."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

M0, d0 = 38000, 2.0          # Gt C in ocean and atmosphere; initial delta-13C, per mil
fig, ax = plt.subplots(figsize=(6.6, 4.2))
ax.axhspan(3900, 12000, color=OCHRE, alpha=0.3, lw=0)
ax.text(-62.5, 10000, "published estimates", fontsize=9, va="center")
for D, c, ls in ((4, BLUE, "-"), (7, RED, "--")):
    x = np.linspace(-65, d0 - D - 1.2, 60)
    ax.plot(x, M0 * D / (d0 - D - x), color=c, ls=ls)
ax.text(-45, 5400, "drop of 7‰", color=RED, fontsize=10)
ax.text(-45, 2550, "drop of 4‰", color=BLUE, fontsize=10)
for x, s in ((-60, "methane\nhydrate"), (-25, "organic\nmatter"), (-6, "volcanic\n$\\mathrm{CO_2}$")):
    ax.axvline(x, color=INK, lw=0.8, ls=":")
    ax.text(x + (1 if x > -60 else 1), 210000, s, ha="left", va="center", fontsize=9)
ax.set_yscale("log"); ax.set_ylim(2000, 400000); ax.set_xlim(-65, 6)
ax.set_xticks([-60, -40, -20, 0]); ax.set_yticks([1e4, 1e5]); ax.set_yticklabels(["10 000", "100 000"])
ax.minorticks_off()
ax.set_xlabel("$\\delta^{13}$C of the added carbon (‰)"); ax.set_ylabel("carbon added (Gt)")
save(fig)
