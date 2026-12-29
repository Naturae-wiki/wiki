"""The four kinds of unconformity, as sketch sections (not to scale)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, axs = plt.subplots(2, 2, figsize=(9, 5.6))
def frame(ax, title):
    ax.set(xlim=(0, 10), ylim=(-0.1, 6.2)); ax.axis("off"); ax.set_title(title, fontsize=11)
def upper(ax, base):
    x = np.linspace(0, 10, 21)
    ax.fill_between(x, base(x), 5.8, color="#e9dcc3", lw=0)
    for y in (4.2, 5.0): ax.plot([0, 10], [y, y], color=INK, lw=0.9)
    ax.plot([0, 10], [5.8, 5.8], color=INK, lw=0.9)
    ax.plot(x, base(x), color=RED, lw=3)
rel = lambda x: 3 + 0.28 * np.sin(1.3 * x) + 0.12 * np.sin(3.1 * x)
flat = lambda x: 3 + 0 * x
# angular
ax = axs[0, 0]; frame(ax, "Angular unconformity")
x = np.linspace(0, 10, 21)
ax.fill_between(x, 0, rel(x), color="#c9d3da", lw=0)
segx, segy = [], []
for x0 in np.arange(-3, 10, 1.1):
    xs = np.linspace(x0, x0 + 4, 60); ys = (xs - x0) * 1.5
    k = (xs >= 0) & (xs <= 10) & (ys <= rel(xs)); 
    if k.any(): segx += [*xs[k][[0, -1]], np.nan]; segy += [*ys[k][[0, -1]], np.nan]
ax.plot(segx, segy, color=INK, lw=1)
upper(ax, rel)
rng = np.random.default_rng(2)
xx = np.arange(0.5, 10, 0.75)
ax.plot(xx, rel(xx) + 0.3, "o", ms=5.5, mfc="#c9d3da", mec=INK, mew=0.8)
ax.text(5, 4.6, "younger", ha="center", va="center", fontsize=9)
ax.text(5, 1, "older", ha="center", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=1.5))
# nonconformity
ax = axs[0, 1]; frame(ax, "Nonconformity")
ax.fill_between(x, 0, rel(x), color="#d9b3ab", lw=0)
px, py = [], []
for _ in range(30):
    xx = rng.uniform(0.3, 9.7); yy = rng.uniform(0.2, 2.9)
    if yy < rel(xx) - 0.3 and not (2.2 < xx < 7.8 and 0.6 < yy < 1.4): px.append(xx); py.append(yy)
ax.plot(px, py, "+", color=INK, ms=6, mew=1)
upper(ax, rel); ax.text(5, 4.6, "younger", ha="center", va="center", fontsize=9)
ax.text(5, 1, "granite", ha="center", va="center", fontsize=9)
# disconformity
ax = axs[1, 0]; frame(ax, "Disconformity")
ch = lambda x: 3 - 1.1 * np.exp(-((x - 6.5) / 1.1) ** 2) + 0.12 * np.sin(2.3 * x)
ax.fill_between(x, 0, ch(x), color="#c9d3da", lw=0)
for y in (0.6, 1.5, 2.4):
    k = ch(x) >= y
    ax.plot(np.where(k, x, np.nan), np.full(21, y), color=INK, lw=1)
upper(ax, ch); ax.text(5, 4.6, "younger", ha="center", va="center", fontsize=9)
ax.text(2.5, 1.05, "older", ha="center", va="center", fontsize=9)
ax.text(6.5, 3.1, "channel", ha="center", va="center", fontsize=9)
# paraconformity
ax = axs[1, 1]; frame(ax, "Paraconformity")
ax.fill_between(x, 0, 3, color="#c9d3da", lw=0)
for y in (0.6, 1.4, 2.2): ax.plot([0, 10], [y, y], color=INK, lw=1)
upper(ax, flat); ax.text(5, 4.6, "fossil zone 7", ha="center", va="center", fontsize=9)
ax.text(5, 2.6, "fossil zone 3", ha="center", va="center", fontsize=9)
fig.tight_layout(); save(fig)
