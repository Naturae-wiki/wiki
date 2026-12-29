"""Black hole mass against bulge velocity dispersion for the 44 active galaxies of Winkel et al.
(arXiv:2411.02488, CC BY 4.0, tables 1 and 4), the relation those authors fit to 86 quiescent
galaxies (row i of table 5) with its scatter, and the momentum-driven prediction.
Used by the page m-sigma-relation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

DATA = """133 7.04 95 6.42 142 6.65 130 7.45 114 7.51 172 7.64 76 6.45 163 7.64 131 7.18 82 7.42 99 7.47
120 6.62 91 7.51 66 7.25 189 7.58 77 6.99 88 6.94 160 7.58 182 8.26 178 7.84 183 7.59 106 7.11 129 6.48
130 8.00 100 7.17 181 8.16 115 7.62 164 7.57 131 7.46 208 6.79 237 7.79 87 6.23 153 7.09 155 8.00
160 6.92 183 7.64 101 7.04 136 7.53 101 8.07 186 9.02 97 7.86 174 7.69 233 8.50 214 9.06"""
v = np.array(DATA.split(), float)
sig, lm = v[::2], v[1::2]
x = np.array([60., 400.])
rel = 8.53 + 4.53 * np.log10(x / 200)
if __name__ == "__main__":
    print(len(sig), np.polyfit(np.log10(sig / 200), lm, 1), np.std(lm - 8.53 - 4.53 * np.log10(sig / 200)))
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    ax.fill_between(x, rel - .34, rel + .34, color=BLUE, alpha=.18, lw=0)
    ax.plot(x, rel, color=BLUE, lw=2.2)
    ax.plot(x, 8.49 + 4 * np.log10(x / 200), "--", color=RED, lw=2)
    ax.plot(sig, lm, "o", color=INK, ms=4)
    ax.set_xscale("log")
    ax.set_xlim(60, 400)
    ax.set_ylim(5.9, 10)
    ax.set_xticks([60, 100, 200, 400], ["60", "100", "200", "400"])
    ax.set_yticks([6, 7, 8, 9, 10], ["10$^6$", "10$^7$", "10$^8$", "10$^9$", "10$^{10}$"])
    ax.minorticks_off()
    ax.set_xlabel("bulge velocity dispersion (km/s)")
    ax.set_ylabel("black hole mass (Suns)")
    ax.text(238, 9.45, "fit to quiescent\ngalaxies", color=BLUE, ha="right", va="center")
    ax.text(270, 8.6, "momentum-\ndriven gas", color=RED, va="center")
    ax.text(235, 6.45, "dots: active galaxies", ha="center")
    fig.tight_layout()
    save(fig)
