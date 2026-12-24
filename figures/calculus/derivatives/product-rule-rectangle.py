"""Growth of a rectangle f by g: two strips and a corner (product rule)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.0, 4.0))
f, g, df, dg = 5.0, 3.0, 1.1, 0.8
for x, y, w, h, col, a in ((0, 0, f, g, INK, .06), (f, 0, df, g, BLUE, .35), (0, g, f, dg, RED, .35), (f, g, df, dg, OCHRE, .6)):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=col, alpha=a, edgecolor="none"))
    ax.add_patch(plt.Rectangle((x, y), w, h, fill=False, edgecolor=INK, lw=1.2))
ax.text(f / 2, g / 2, r"$f\,g$", ha="center", va="center", fontsize=15)
ax.text(f + df / 2, g / 2, r"$g\,\Delta f$", ha="center", va="center", fontsize=13)
ax.text(f / 2, g + dg / 2, r"$f\,\Delta g$", ha="center", va="center", fontsize=13)
ax.annotate(r"$\Delta f\,\Delta g$", (f + df / 2, g + dg / 2), (f + df + 0.5, g + dg + 0.2), fontsize=13,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
for x, s in ((f / 2, "$f$"), (f + df / 2, r"$\Delta f$")):
    ax.text(x, -0.15, s, ha="center", va="top", fontsize=13)
for y, s in ((g / 2, "$g$"), (g + dg / 2, r"$\Delta g$")):
    ax.text(-0.15, y, s, ha="right", va="center", fontsize=13)
ax.set_xlim(-0.8, 7.8); ax.set_ylim(-0.7, 4.5)
bare(ax)
save(fig)
