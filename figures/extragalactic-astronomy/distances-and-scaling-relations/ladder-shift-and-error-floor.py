"""How the middle rung of the extragalactic distance ladder works, and what limits it.

(a) Mean apparent V magnitude of Cepheids against period in four galaxies, free of dust: one
period-luminosity relation, M_V = -4.05 - 2.43 (log P - 1), moved down by the distance modulus of each
galaxy (Large Magellanic Cloud 18.477, NGC 4258 29.397, NGC 1365 31.335, NGC 3147 33.094; values
collected by the H0DN Collaboration). (b) Relative distance error against the number of calibrating
galaxies, each with an independent error of 0.158 mag, for a shared anchor error of 0.032 mag
(NGC 4258 alone), 0.019 mag (two anchors) and zero.
Used by content/extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams.update({"font.size": 13, "svg.fonttype": "none"})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.7))
P = np.array([3, 60])
gal = [("Large Magellanic Cloud", 18.477, OCHRE, "-"), ("NGC 4258", 29.397, RED, "-"),
       ("NGC 1365", 31.335, BLUE, "--"), ("NGC 3147", 33.094, GREEN, "-.")]
f = lambda p, mu: mu - 4.05 - 2.43 * (np.log10(p) - 1)
for name, mu, c, ls in gal:
    a.plot(P, f(P, mu), color=c, ls=ls)
    if mu < 20:
        a.text(3.2, f(3.2, mu) + 1.4, name, color=c, fontsize=12.5, va="center")
    else:
        a.text(65, f(60, mu), name, color=c, fontsize=12.5, va="center")
a.annotate("", (30, f(30, 29.397)), (30, f(30, 18.477)), arrowprops=dict(arrowstyle="<->", color=INK))
a.text(28, 20.6, "shift = difference\nof distance moduli\n(10.92 mag)", ha="right", va="center", fontsize=12.5)
a.set_xscale("log")
a.set_xticks([3, 10, 30, 60], ["3", "10", "30", "60"])
a.minorticks_off()
a.set_ylim(32.5, 11)
a.set_xlim(2.7, 190)
a.set_xlabel("period (days)")
a.set_ylabel("mean apparent magnitude V")
a.set_title("(a) one relation, four distances")
N = np.unique(np.round(np.logspace(0, 3, 40)))
for s, c, ls, t, y in [(0.032, RED, "-", "one anchor", 1.85), (0.0192, BLUE, "--", "two anchors", 1.21),
                       (0, OCHRE, ":", "perfect anchor", 0.27)]:
    b.plot(N, 46.05 * np.sqrt(s**2 + 0.025 / N), color=c, ls=ls)
    b.text(1050 if s else 95, y if s else 0.45, t, color=c, ha="right", va="center", fontsize=12.5)
b.set_xscale("log")
b.set_yscale("log")
b.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
b.set_yticks([0.2, 0.5, 1, 2, 5, 10], ["0.2", "0.5", "1", "2", "5", "10"])
b.minorticks_off()
b.set_xlabel("number of calibrating galaxies")
b.set_ylabel("error of the distance scale (%)")
b.set_title("(b) what averaging cannot remove")
fig.tight_layout(w_pad=2.5)
save(fig)
