"""How Type Ia supernovae are turned into standardisable candles.

(a) Schematic light curves in blue light, all with one shape stretched in time by 0.8, 1 and 1.2 (not
data): the slower ones are drawn brighter, and the drop in the 15 days after the peak is marked.
(b) Simulated supernovae of the page's own code (first 65 of 400): difference between the peak
magnitude and the one expected at the redshift, against colour, before and after correction.
Used by content/extragalactic-astronomy/distances-and-scaling-relations/supernovae-as-standard-candles.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams.update({"font.size": 13, "svg.fonttype": "none"})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.8))
shape = lambda t: 0.978 * (np.sqrt(1 + (t / 8) ** 2) - 1)   # magnitudes below peak, 1.1 at 15 days
t = np.linspace(-10, 30, 41)
for s, x, c, ls, name in [(1.2, 2, BLUE, "--", "slow, bright"), (1.0, 0, INK, "-", "average"),
                          (0.8, -2, RED, "-.", "fast, faint")]:
    M = -19.25 - 0.148 * x + shape(t / s)
    a.plot(t, M, color=c, ls=ls)
    a.text(30.7, M[-1], name, color=c, va="center", fontsize=12.5)
    p, q = -19.25 - 0.148 * x, -19.25 - 0.148 * x + shape(15 / s)
    a.plot([0, 15], [p, q], "o", color=c, ms=6)
    print(s, round(float(q - p), 2))
a.axvline(15, color=INK, lw=0.8, ls=":")
a.text(14, -15.2, "15 days", ha="right", fontsize=12.5)
a.set_ylim(-14.9, -19.8)
a.set_xlim(-11, 46)
a.set_xticks([-10, 0, 10, 20, 30])
a.set_xlabel("days from peak (rest frame)")
a.set_ylabel("absolute magnitude (blue)")
a.set_title("(a) slower is brighter (schematic)")

rng = np.random.default_rng(1)
n = 400
x1, c, noise = rng.normal(0, 1, n), rng.normal(0, 0.1, n), rng.normal(0, 0.12, n)
r = -0.148 * x1 + 3.09 * c + noise
al, be, off = np.linalg.lstsq(np.column_stack([-x1, c, np.ones(n)]), r, rcond=None)[0]
k = slice(0, 65)
b.plot(c[k], r[k], "o", mfc="none", mec=OCHRE, ms=6, label="as observed")
b.plot(c[k], (r + al * x1 - be * c - off)[k], "o", color=BLUE, ms=4, label="corrected")
b.plot([-0.24, 0.24], [-0.24 * be, 0.24 * be], color=OCHRE, lw=1.3)
b.axhline(0, color=BLUE, lw=1.3)
b.set_ylim(1.15, -1.15)
b.set_xlabel("colour c (blue to red)")
b.set_ylabel("magnitude minus expected")
b.set_title("(b) removing the trends (simulated)")
b.legend(loc="lower left", fontsize=12.5, handletextpad=0.2)
fig.tight_layout(w_pad=2)
save(fig)
