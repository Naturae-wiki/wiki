import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: an invented report plotted as a station model. Right: how wind barbs add up.
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1.75, 1]))
bare(a)
a.set_xlim(-4.6, 4.6); a.set_ylim(-3.3, 3.0)
a.add_patch(plt.Circle((0, 0), 0.28, color=INK))


def barb(ax, x0, y0, L, pennants, full, half):
    """Staff for a wind FROM the south, northern hemisphere: ticks on the west side, slanting outwards."""
    ax.plot([x0, x0], [y0, y0 - L], color=INK, lw=2)
    y = y0 - L
    for _ in range(pennants):
        ax.fill([x0, x0 - 0.62, x0], [y, y, y + 0.36], color=INK)
        y += 0.48
    for _ in range(full):
        ax.plot([x0, x0 - 0.62], [y, y - 0.2], color=INK, lw=2)
        y += 0.26
    for _ in range(half):
        if y == y0 - L:
            y += 0.26
        ax.plot([x0, x0 - 0.31], [y, y - 0.1], color=INK, lw=2)
        y += 0.26


barb(a, 0, -0.28, 2.1, 0, 2, 1)
big = dict(fontsize=17, ha="center", va="center", color=INK)
a.text(-1.0, 0.95, "14", **big)
a.text(-1.0, -0.95, "11", **big)
a.text(1.1, 0.95, "043", **big)
a.text(1.0, 0.0, "\u221224", **big)
a.plot([1.5, 1.85], [0.17, -0.17], color=INK, lw=2)
a.plot([-0.93, -0.68], [0, 0], "o", color=INK, ms=5)
s = dict(fontsize=9.5, color=BLUE, va="center")
ann = dict(arrowstyle="-", color=BLUE, lw=0.8)
for txt, xy, xt, ha in [
    ("temperature\n14 °C", (-1.4, 1.0), (-2.4, 1.7), "right"),
    ("light rain", (-1.05, 0), (-2.4, 0.2), "right"),
    ("dew point\n11 °C", (-1.4, -0.95), (-2.4, -1.3), "right"),
    ("overcast (8/8)", (-0.05, 0.3), (-0.3, 2.45), "center"),
    ("pressure\n1004.3 hPa", (1.6, 1.05), (2.4, 1.7), "left"),
    ("fell by 2.4 hPa\nin 3 hours", (1.95, 0.0), (2.4, 0.0), "left"),
    ("south wind,\n25 kn", (0.05, -1.8), (1.2, -2.0), "left"),
]:
    a.annotate(txt, xy, xt, ha=ha, arrowprops=ann, **s)
b.axis("off")
b.set_xlim(0, 4); b.set_ylim(-3.3, 3.0)
b.set_aspect("equal")
for i, (n, lab) in enumerate([((0, 0, 1), "5 kn"), ((0, 1, 0), "10 kn"), ((0, 1, 1), "15 kn"), ((1, 1, 1), "65 kn")]):
    x, y = (0.9, 2.3) if i == 0 else (2.9, 2.3) if i == 1 else (0.9, -0.7) if i == 2 else (2.9, -0.7)
    b.add_patch(plt.Circle((x, y), 0.14, fill=False, ec=INK, lw=1.5))
    barb(b, x, y - 0.14, 1.5, *n)
    b.text(x + 0.2, y - 1.0, lab, fontsize=10, color=INK, va="center")
fig.tight_layout()
save(fig)
