"""Share of the allowable stress used by the own weight of the main member, against span."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

g = 77.0  # kN/m3
def limit(sig, ratio, kind):
    if kind == "beam":
        return 8 * 0.35 * ratio * sig / g
    return 8 * ratio * sig / g / np.sqrt(1 + 16 * ratio**2)
Lb, Lc = limit(200e3, 1 / 20, "beam"), limit(700e3, 1 / 10, "cable")
print(Lb, Lc, [(L, L / Lc) for L in (500, 1000, 2000, 3000)], [(L, L / Lb) for L in (50, 100, 200)])
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for Lm, c, ls, t, y in ((Lb, RED, "--", "steel I-beam\ndepth = span/20", .55), (Lc, BLUE, "-", "steel cable\nsag = span/10", .45)):
    L = np.geomspace(10, Lm, 40)
    ax.plot(L, 100 * L / Lm, color=c, ls=ls)
    ax.plot([Lm], [100], "o", color=c)
ax.text(105, 72, "steel I-beam,\ndepth = span/20", ha="right", va="center")
ax.text(1500, 60, "steel cable,\nsag = span/10", ha="right", va="center")
ax.set_xscale("log")
ax.set_xticks([10, 100, 1000, 10000], ["10", "100", "1000", "10 000"])
ax.minorticks_off()
ax.set_yticks([0, 50, 100])
ax.set_ylim(0, 105)
ax.set_xlabel("span (m), logarithmic scale")
ax.set_ylabel("stress used by\nown weight (%)")
save(fig)
