"""Van Krevelen diagram from plant matter to coal, and a sketch of a coal-bearing cycle."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1.25, 1]))


def ratios(c, h, o):
    c, h, o = c / 12.011, h / 1.008, o / 15.999
    return o / c, h / c


cel, lig, coal = ratios(44, 6, 49), ratios(54, 6, 30), ratios(84.4, 5.4, 6.7)
for p, m, name, dx, dy, ha in [(cel, "s", "cellulose", 0, -0.12, "center"), (lig, "o", "lignin", 0.02, 0.05, "left"),
                               (coal, "D", "coal", 0, 0.07, "center")]:
    ax.plot(*p, m, color=INK, ms=7)
    ax.text(p[0] + dx, p[1] + dy, name, ha=ha)


def lose(p, c=0, h=0, o=0):
    return (p[0] - o) / (1 - c), (p[1] - h) / (1 - c)


# computed route from lignin to coal: water, then carbon dioxide
n = 54 / 12.011
mid = lose(lig, h=2 * 1.319 / n, o=1.319 / n)
ax.annotate("", mid, lig, arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8, shrinkA=5, shrinkB=0))
ax.annotate("", coal, mid, arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=4))
ax.text(0.30, 0.98, "− water", color=BLUE)
ax.text(0.13, 0.63, "− carbon dioxide", color=RED)
e = lose(coal, c=0.08, h=0.32)
ax.annotate("", e, coal, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8, ls="--", shrinkA=5, shrinkB=0))
ax.text(0.085, 0.45, "− methane")
ax.set(xlim=(0, 1), ylim=(0.3, 1.9), xlabel="atomic ratio O/C", ylabel="atomic ratio H/C",
       xticks=[0, 0.5, 1], yticks=[0.5, 1, 1.5], title="From wood to coal")

beds = [("sandstone", 1.5, "#e6d7b0"), ("mudstone", 0.9, "#cfcac2"),
        ("seat earth, roots", 0.7, "#ddd3c4"), ("coal", 0.4, INK),
        ("marine shale", 0.9, "#b4b2ae"), ("limestone", 0.6, "#c9d8e2"),
        ("mudstone", 0.7, "#cfcac2")]
y = 0
for name, h, col in beds:
    bx.add_patch(plt.Rectangle((0, y), 1, h, fc=col, ec=INK, lw=0.8))
    bx.text(1.1, y + h / 2, name, va="center")
    if name.startswith("sand"):
        n = 15 if h > 1 else 8
        rng = np.random.default_rng(2)
        bx.plot(rng.uniform(0.08, 0.92, n), y + rng.uniform(0.12, h - 0.12, n), ".", color=INK, ms=2.5)
    if name.startswith("seat"):
        for x in (0.2, 0.5, 0.8):
            bx.plot([x, x - 0.05, x, x + 0.05], [y + h, y + 0.2, y + 0.5, y + 0.15], color=INK, lw=0.8)
    y += h
arrow(bx, (-0.25, 0.3), (0, 5.0), lw=1.2)
bx.text(-0.45, 3.1, "younger", rotation=90, va="center", ha="center")
bx.set(xlim=(-0.6, 3.3), ylim=(-0.1, y + 0.1), title="One cycle (sketch)")
bx.axis("off")
fig.tight_layout()
save(fig)
