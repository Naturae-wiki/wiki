"""Left: Goldich order of resistance. Right: chemical index of alteration against the share of base cations leached (computed)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.5), gridspec_kw=dict(wspace=0.28, width_ratios=[1.15, 1]))
box = dict(boxstyle="square,pad=0.3", fc="#f3efe6", ec=INK, lw=0.9)
for x, names in ((2.3, ["olivine", "pyroxene", "amphibole", "biotite"]),
                 (6.6, ["calcium-rich plagioclase", None, None, "sodium-rich plagioclase"])):
    for i, n in enumerate(names):
        if n: a.text(x, 7 - i, n, ha="center", va="center", fontsize=10, bbox=box)
for i in range(3): arrow(a, (2.3, 6.68 - i), (0, -0.36), lw=1.2)
arrow(a, (6.6, 6.65), (0, -2.3), lw=1.2)
for i, n in enumerate(["K-feldspar", "muscovite", "quartz"]):
    a.text(4.45, 2.9 - i, n, ha="center", va="center", fontsize=10, bbox=box)
    if i < 2: arrow(a, (4.45, 2.58 - i), (0, -0.36), lw=1.2)
arrow(a, (2.6, 3.65), (1.2, -0.4), lw=1.2); arrow(a, (6.3, 3.65), (-1.2, -0.4), lw=1.2)
arrow(a, (-0.35, 7.2), (0, -6.5), lw=1.6)
a.text(-0.6, 4, "increasing resistance", rotation=90, ha="right", va="center", fontsize=10)
a.set_xlim(-1.4, 9.2); a.set_ylim(0.4, 7.5); a.axis("off")

f = np.linspace(0, 1, 21)
cia = lambda f: 4700 / (47 + 53 * (1 - f))
b.plot(100 * f, cia(f), color=INK)
for q in (0, 0.5, 0.78):
    b.plot(100 * q, cia(q), "o", color=RED, ms=6)
b.annotate("fresh crust, 47", (0, 47), (8, 45.5), fontsize=9.5, va="center")
b.annotate("half leached, 64", (50, 63.9), (54, 61.5), fontsize=9.5, va="center")
b.annotate("78% leached, 80", (78, 80.1), (73, 82), fontsize=9.5, va="center", ha="right")
b.axhline(100, color=BLUE, ls="--", lw=1); b.text(2, 97.5, "pure kaolinite, 100", fontsize=9.5, va="center", color=BLUE)
b.set(xlim=(-2, 101), ylim=(40, 102), xticks=[0, 50, 100], yticks=[40, 60, 80, 100],
      xlabel="Ca, Na and K removed (%)", ylabel="CIA")
save(fig)
