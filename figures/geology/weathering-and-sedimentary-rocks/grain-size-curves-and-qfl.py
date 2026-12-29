"""Left: cumulative grain-size curves of two model sands. Right: QFL triangle with Dott boundaries and three example sands."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

from math import erf
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.5), gridspec_kw=dict(wspace=0.08, width_ratios=[1.1, 1]))
ph = np.r_[np.linspace(-4, 0.6, 7), np.linspace(1, 3.4, 13), np.linspace(4, 9, 8)]
cdf = lambda m, s: np.array([50 * (1 + erf((x - m) / s / 2 ** 0.5)) for x in ph])
a.plot(ph, cdf(2.2, 0.4), color=INK); a.plot(ph, cdf(2, 2.5), color=RED, ls="--")
a.text(1.6, 80, "sorting\n0.40 phi", fontsize=9.5, va="top", ha="right"); a.text(-0.3, 30, "sorting\n2.5 phi", fontsize=9.5, ha="right", color=RED)
for x in (-1, 4, 8): a.axvline(x, color="#999", lw=0.8, ls=":")
for x, t in ((-2.5, "gravel"), (1.5, "sand"), (6, "silt"), (8.6, "clay")): a.text(x, 103.5, t, ha="center", fontsize=9.5)
a.set(xlim=(-4, 9.2), ylim=(0, 101), xticks=[-4, -1, 4, 8], yticks=[0, 50, 100], ylabel="Coarser (%)")
a.set_xticklabels(["−4\n16 mm", "−1\n2 mm", "4\n63 µm", "8\n4 µm"]); a.set_xlabel("Grain size (phi)")

H = 3 ** 0.5 / 2
P = lambda q, f, l: ((l + q / 2) / 100, q * H / 100)
def line(p, q, **k): b.plot(*zip(P(*p), P(*q)), **{**dict(color=INK, lw=1), **k})
for p, q in (((100, 0, 0), (0, 100, 0)), ((0, 100, 0), (0, 0, 100)), ((0, 0, 100), (100, 0, 0))): line(p, q, lw=1.6)
line((90, 10, 0), (90, 0, 10)); line((90, 5, 5), (0, 50, 50))
for p, t, d, ha in (((100, 0, 0), "Q quartz", (0, .03), "center"), ((0, 100, 0), "F feldspar", (0, -.07), "center"), ((0, 0, 100), "L rock grains", (0, -.07), "center")):
    x, y = P(*p); b.text(x + d[0], y + d[1], t, ha=ha, fontsize=10)
b.text(0.345, 0.27, "feldspathic\narenite", ha="center", fontsize=9.5); b.text(0.65, 0.27, "lithic\narenite", ha="center", fontsize=9.5)
b.annotate("quartz arenite", P(94, 4, 2), (0.62, 0.84), fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.8))
for p, m, t, d, ha in (((60, 30, 10), "o", "A", (0.035, 0), "left"), ((55, 10, 35), "s", "B", (0.035, 0), "left"), ((15, 25, 60), "^", "C", (0.035, 0.0), "left")):
    x, y = P(*p); b.plot(x, y, m, color=RED, ms=7); b.text(x + d[0], y + d[1], t, fontsize=10, va="center", ha=ha)
b.set_aspect("equal"); b.axis("off"); b.set_xlim(-0.08, 1.08); b.set_ylim(-0.1, 0.95)
save(fig)
