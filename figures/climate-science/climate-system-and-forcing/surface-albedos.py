import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rows = [("open ocean", .06, .06), ("conifer forest", .08, .15), ("deciduous forest", .15, .18), ("bare soil", .17, .17),
        ("green grass", .25, .25), ("desert sand", .40, .40), ("sea ice", .50, .70), ("fresh snow", .80, .90)]
fig, ax = plt.subplots(figsize=(7, 3.8), layout="constrained")
for i, (n, lo, hi) in enumerate(rows):
    if hi > lo:
        ax.plot([lo, hi], [i, i], color=BLUE, lw=7, solid_capstyle="butt")
    else:
        ax.plot(lo, i, "o", color=BLUE, ms=8)
ax.axvline(0.30, color=RED, ls="--", lw=1.3)
ax.text(0.315, 0, "planet, about 0.30", color=RED, va="center")
ax.set_yticks(range(len(rows)), [r[0] for r in rows])
ax.set(xlim=(0, 1), ylim=(-0.6, 7.6), xlabel="albedo")
save(fig)
