"""Left: zones of a porphyry deposit. Centre: section of a massive sulfide mound. Right: grade-tonnage curves of a model deposit with lognormal grades."""
import re
import sys
from math import erf
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(9.6, 3.9), gridspec_kw=dict(width_ratios=[1, 1, 1.05], left=0.01, right=0.93, top=0.9, bottom=0.16, wspace=0.12))
for a, t in ((ax, "porphyry deposit"), (bx, "sea-floor massive sulfide")):
    a.set(xlim=(0, 10), ylim=(0, 10), xticks=[], yticks=[])
    a.grid(False)
    a.set_title(t, fontsize=11)
    for s in a.spines.values():
        s.set_visible(False)

# porphyry: nested shells around a stock
ax.fill([0, 10, 10, 0], [0, 0, 9.4, 9.4], color="#efeadd", lw=0)
t = np.linspace(0, np.pi, 19)
for w, h, c in ((4.4, 7.6, "#cfd8bd"), (3.0, 6.4, "#e6cf9a"), (1.75, 4.9, "#c97b63")):
    ax.fill(5 + w * np.cos(t), 0.0 + 1.2 + h * np.sin(t), facecolor=c, edgecolor=INK, lw=0.8)
ax.fill([0, 10, 10, 0], [0, 0, 1.2, 1.2], color="#efeadd", lw=0)
ax.fill([1.5, 8.5, 7.2, 5.6, 5.45, 4.55, 4.4, 2.8], [0, 0, 1.0, 1.5, 4.6, 4.6, 1.5, 1.0], facecolor="#f6f3ec", edgecolor=INK, lw=1.2)
for x0, y0, dx, dy in ((3.6, 3.0, 1.0, 1.1), (3.7, 4.4, 1.2, -0.6), (5.6, 5.0, 0.8, -1.0), (5.7, 2.6, 0.8, 1.3), (5.5, 3.2, 1.1, -0.3)):
    ax.plot([x0, x0 + dx], [y0, y0 + dy], color=INK, lw=1.6)
ax.plot([0, 10], [9.4, 9.4], color=INK, lw=1.4)
ax.text(5, 0.35, "granitic magma", ha="center", fontsize=9.5)
ax.text(5, 5.35, "1", ha="center", va="center", fontsize=12)
ax.text(5, 6.85, "2", ha="center", va="center", fontsize=12)
ax.text(5, 8.2, "3", ha="center", va="center", fontsize=12)

# massive sulfide: sea, volcanic floor, stringer cone, mound, apron
bx.fill([0, 10, 10, 0], [4.6, 4.6, 9.9, 9.9], color="#dbe6ee", lw=0)
bx.fill([0, 10, 10, 0], [0, 0, 4.6, 4.6], color="#e4dfd2", lw=0)
bx.fill([3.1, 6.9, 5.7, 4.3], [4.6, 4.6, 0.6, 0.6], facecolor="#b9c4a4", edgecolor=INK, lw=0.8)
for x0, y0, x1, y1 in ((4.6, 0.9, 4.0, 4.4), (5.3, 0.9, 5.9, 4.4), (5.0, 0.8, 5.0, 4.5), (4.5, 2.5, 5.0, 3.6), (5.6, 2.3, 5.1, 3.2)):
    bx.plot([x0, x1], [y0, y1], color=RED, lw=1.6)
bx.fill([0.5, 9.5, 7.2, 2.8], [4.6, 4.6, 4.95, 4.95], facecolor="#c9a24a", edgecolor=INK, lw=0.8)
bx.fill([2.4, 3.5, 4.5, 5.5, 6.5, 7.6], [4.6, 5.7, 6.2, 6.2, 5.7, 4.6], facecolor="#8a837a", edgecolor=INK, lw=1)
bx.fill([4.75, 4.85, 5.15, 5.25], [6.2, 7.4, 7.4, 6.2], facecolor="#8a837a", edgecolor=INK, lw=1)
bx.fill([4.9, 4.2, 4.6, 5.2, 6.1, 5.9, 5.1], [7.4, 8.4, 9.3, 9.4, 9.2, 8.3, 7.4], color=INK, alpha=0.6, lw=0)
arrow(bx, (0.7, 4.3), (1.2, -2.6), BLUE, 2)
arrow(bx, (2.2, 1.3), (1.9, -0.6), BLUE, 2)
arrow(bx, (9.3, 4.3), (-1.2, -2.6), BLUE, 2)
arrow(bx, (7.8, 1.3), (-1.9, -0.6), BLUE, 2)
bx.text(8.2, 5.3, "apron", ha="center", fontsize=9.5)
bx.text(2.7, 6.1, "mound", ha="center", fontsize=9.5)
bx.text(5, 0.12, "stringers", ha="center", fontsize=9.5)
bx.text(1.3, 8.8, "sea", fontsize=9.5)

# lognormal grades: 1000 Mt, mean 0.5 % copper, log-standard deviation 0.7
s, m = 0.7, 0.5
mu = np.log(m) - s * s / 2
Phi = lambda u: 0.5 * (1 + erf(u / 2 ** 0.5))
c = np.array([0.02, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
T = np.array([1000 * (1 - Phi((np.log(q) - mu) / s)) for q in c])
M = np.array([1000 * m / 100 * (1 - Phi((np.log(q) - mu - s * s) / s)) for q in c])
print(list(zip(c, T.round(), (100 * M / T).round(2), M.round(2))))
cx.plot(c, T, color=BLUE, lw=2.2)
cx.set(xlim=(0, 1), ylim=(0, 1050), xlabel="cut-off grade (% Cu)", xticks=[0, 0.5, 1], yticks=[0, 500, 1000])
cx.set_yticks([0, 500, 1000], ["0", "500", "1000"])
pos = cx.get_position()
cx.set_position([pos.x0 + 0.055, pos.y0, pos.width - 0.055, pos.height])
cx.set_title("ore (Mt)", fontsize=11, loc="left", color=BLUE)
dx = cx.twinx()
dx.plot(c, 100 * M / T, color=RED, lw=2.2, ls="--")
dx.set(ylim=(0, 1.575), yticks=[0, 0.75, 1.5])
dx.spines["right"].set_visible(True)
dx.grid(False)
dx.set_title("mean grade (%)", fontsize=11, loc="right", color=RED)
save(fig)

# no indentation inside the outlines: keeps the file small
svg = Path(__file__).with_suffix(".svg")
svg.write_text(re.sub(r"\n\s*(?=[LMQz<])", "\n", svg.read_text()))
