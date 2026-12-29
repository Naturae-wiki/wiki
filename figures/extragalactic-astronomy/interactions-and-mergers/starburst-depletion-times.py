"""Star formation rate against mass of star-forming gas on logarithmic axes, with lines of constant depletion time.
Band: 1 to 2 Gyr, main-sequence galaxies; line at 0.1 Gyr: typical of starbursts. The mark is the
page's example of 1e10 solar masses of gas and 149 per year.
Used by extragalactic-astronomy/interactions-and-mergers/starburst-galaxies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
fig, ax = plt.subplots(figsize=(6.6, 4.6))
m = np.array([1e8, 1e11])
ax.fill_between(m, m / 2e9, m / 1e9, color=BLUE, alpha=0.25, lw=0)
ax.loglog(m, m / 1e9, color=BLUE, lw=1)
ax.loglog(m, m / 2e9, color=BLUE, lw=1)
ax.loglog(m, m / 1e8, color=RED, ls="--")
ax.plot([1e10], [149], "o", color=INK)
ax.annotate("example of\nthis page", (1e10, 149), (1.6e9, 260), ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=INK, shrinkB=5))
ax.annotate("", (1e10, 125), (1e10, 8), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
ax.text(1.15e10, 50, "used faster", va="center")
ax.text(1.15e8, 45, "gone in 0.1 billion years", color=RED)
ax.text(6e8, 0.12, "gone in 1 to 2 billion years\n(main sequence)", color=BLUE, va="center")
ax.set(xlim=(1e8, 1e11), ylim=(0.04, 1000), xlabel="star-forming gas (solar masses)",
       ylabel="star formation rate (solar masses / yr)")
ax.set_xticks([1e8, 1e9, 1e10, 1e11], ["10⁸", "10⁹", "10¹⁰", "10¹¹"])
ax.set_yticks([0.1, 1, 10, 100, 1000], ["0.1", "1", "10", "100", "1000"])
ax.minorticks_off()
save(fig)
