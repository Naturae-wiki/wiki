"""Left: kinds of biozone from invented ranges. Right: chance of missing a species that is present."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.5), gridspec_kw=dict(width_ratios=[1.35, 1]))
ranges = dict(A=(4, 22), B=(14, 31), C=(27, 46), D=(37, 46))
for i, (n, (lo, hi)) in enumerate(ranges.items()):
    a.plot([i, i], [lo, hi], color=INK, lw=3)
    a.plot([i - 0.15, i + 0.15], [lo, lo], color=INK, lw=2)
    if hi < 46:
        a.plot([i - 0.15, i + 0.15], [hi, hi], color=INK, lw=2)
    a.text(i, lo - 2.8, n, ha="center")
for y in (4, 14, 22, 27, 37):
    a.plot([-0.4, 3.5], [y, y], color=INK, lw=0.6, ls=":")
for lo, hi, x, name, g in [(4, 22, 3.6, "taxon range:\nA", 0.1), (14, 22, 5.0, "concurrent:\nA and B", 0.3), (27, 37, 3.6, "interval: base\nof C to base of D", 0.1)]:
    a.bar(x, hi - lo, bottom=lo, width=0.3, align="edge", color=(0.17, 0.15, 0.14, g), edgecolor=INK, lw=1)
    a.text(x + 0.42, 9 if lo == 4 else (lo + hi) / 2, name, va="center", fontsize=9)
a.set(xlim=(-0.5, 6.7), ylim=(0, 47), ylabel="height in the section (m)")
a.set_xticks([]); a.spines["bottom"].set_visible(False); a.set_yticks([0, 20, 40]); a.set_title("Ranges and zones", fontsize=10)

x = np.linspace(0, 10, 21)
b.plot(x, np.exp(-x / 2), color=BLUE)
x95 = 2 * np.log(20)
b.plot([0, x95, x95], [0.05, 0.05, 0], color=RED, lw=1, ls="--")
b.plot(x95, 0.05, "o", color=RED)
b.text(5.0, 0.12, "5% at 6.0 m", color=RED)
b.set(xlim=(0, 10), ylim=(0, 1), xlabel="thickness lived through (m)", ylabel="chance of finding none")
b.set_xticks([0, 5, 10]); b.set_yticks([0, 0.5, 1]); b.set_title("One find every 2 m on average", fontsize=10)
fig.tight_layout()
save(fig)
svg = Path(__file__).with_suffix(".svg")  # drop indentation to keep the file small
svg.write_text("\n".join(l.strip() for l in svg.read_text().splitlines()) + "\n")
