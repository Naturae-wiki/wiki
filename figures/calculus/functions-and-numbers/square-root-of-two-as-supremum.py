import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

r = np.sqrt(2)
fig, axes = plt.subplots(2, 1, figsize=(6.4, 3.4))
panels = [(1.35, 1.55, [1.4, 1.41], [1.5, 1.42], "%.2f", (1.41, 1.42)),
          (1.4095, 1.4205, [1.41, 1.414], [1.42, 1.415], "%.3f", None)]
for ax, (lo, hi, below, above, fmt, shade) in zip(axes, panels):
    w = hi - lo
    ax.plot([lo, hi], [0, 0], color=INK, lw=1.2)
    if shade:
        ax.axvspan(*shade, ymin=0.35, ymax=0.65, color=OCHRE, alpha=0.35, lw=0)
    for pts, c in ((below, BLUE), (above, RED)):
        for x in pts:
            ax.plot(x, 0, "o", color=c, ms=6)
            near = shade is not None and x in shade
            if x == 1.4 and shade:
                ax.text(x, -0.32, fmt % x, color=c, ha="right", va="top")
                continue
            if x in (1.414, 1.415):
                left = x == 1.414
                ax.text(x + (0.015 if left else -0.015) * w, -0.32, fmt % x, color=c, ha="right" if left else "left", va="top")
                continue
            dx = 0 if not near else (0 if c == BLUE else 0.02 * w)
            ax.text(x + dx, -0.32, fmt % x, color=c, ha="center" if not near else ("center" if c == BLUE else "left"), va="top")
    ax.plot([r, r], [-0.2, 0.42], color=INK, lw=1.5)
    ax.text(r, 0.5, r"$\sqrt{2}$", ha="center", va="bottom")
    ax.text(lo + 0.02 * w, 0.5, "in $A$", color=BLUE, ha="left", va="bottom")
    ax.text(hi - 0.02 * w, 0.5, "upper bounds", color=RED, ha="right", va="bottom")
    ax.set_xlim(lo, hi)
    ax.set_ylim(-1, 1)
    ax.axis("off")
save(fig)
