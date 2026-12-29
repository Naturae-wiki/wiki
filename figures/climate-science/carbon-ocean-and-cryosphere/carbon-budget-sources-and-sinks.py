import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# GtC per year, Global Carbon Budget 2025; the fossil term of the decade closes the balance
DATA = {"2015-2024": ((9.8, 1.4), (5.6, 3.2, 2.4)), "2024": ((10.3, 1.3), (7.9, 3.4, 1.9))}
fig, ax = plt.subplots(figsize=(6.4, 4))
for i, (name, (src, snk)) in enumerate(DATA.items()):
    for x, vals, labs, cols in ((3 * i, src, ("fossil", "land use"), (INK, OCHRE)),
                                (3 * i + 1.1, snk, ("air", "ocean", "land"), (RED, BLUE, GREEN))):
        base = 0
        for v, lab, col in zip(vals, labs, cols):
            ax.bar(x, v, 1, bottom=base, color=col, edgecolor="white")
            ax.text(x, base + v / 2, f"{lab} {v}", ha="center", va="center", color="white", fontsize=9)
            base += v
ax.set_xticks([0.55, 3.55], list(DATA))
ax.set_ylabel("GtC per year")
ax.set_ylim(0, 14)
save(fig)
