import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Four structures that show which way was up (sketches, not to scale).
rng = np.random.default_rng(4)
fig, axs = plt.subplots(1, 4, figsize=(10, 2.9))
SAND, MUD = "#f0e0bd", "#b9ada0"
for ax, t in zip(axs, ("graded bed", "wave ripples", "mud cracks", "flute casts")):
    ax.set_xlim(0, 4); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(t, fontsize=11)
a = axs[0]
a.fill([0, 4, 4, 0], [0, 0, 4, 4], fc=SAND, ec=INK, lw=1)
for z, s, n in ((0.3, 90, 7), (0.85, 55, 9), (1.35, 30, 11), (1.8, 16, 13), (2.2, 8, 14), (2.55, 3, 14)):
    x = np.linspace(0.22, 3.78, n)
    a.scatter(x, z + rng.uniform(-0.06, 0.06, n), s=s, fc="white", ec=INK, lw=0.7)
a.fill([0, 4, 4, 0], [2.85, 2.85, 4, 4], fc=MUD, ec=INK, lw=1); a.text(2, 3.4, "mud", ha="center", va="center")
b = axs[1]
x = np.linspace(0, 4, 49)
crest = 0.55 * (1 - np.abs(np.sin(np.pi * x / 1.33))) ** 1.0
b.fill_between(x, 0, 2 + crest, color=SAND, lw=0)
b.fill_between(x, 2 + crest, 4, color=MUD, lw=0)
b.plot(x, 2 + crest, color=INK, lw=1.8)
b.text(2, 3.4, "sharp crests up", ha="center", va="center")
b.plot([0, 4, 4, 0, 0], [0, 0, 4, 4, 0], color=INK, lw=1)
c = axs[2]
c.fill([0, 4, 4, 0], [0, 0, 2.6, 2.6], fc=MUD, ec="none")
c.fill([0, 4, 4, 0], [2.6, 2.6, 4, 4], fc=SAND, ec="none")
for x0, d in ((0.7, 1.5), (1.9, 1.9), (3.2, 1.4)):
    c.fill([x0 - 0.17, x0 + 0.17, x0], [2.61, 2.61, 2.6 - d], fc=SAND, ec="none")
    c.plot([x0 - 0.17, x0, x0 + 0.17], [2.6, 2.6 - d, 2.6], color=INK, lw=1.3)
for p, q in ((0, 0.53), (0.87, 1.73), (2.07, 3.03), (3.37, 4)):
    c.plot([p, q], [2.6, 2.6], color=INK, lw=1.3)
c.text(2, 3.4, "sand", ha="center", va="center"); c.text(2.55, 0.35, "mud", ha="center")
c.plot([0, 4, 4, 0, 0], [0, 0, 4, 4, 0], color=INK, lw=1)
d = axs[3]
d.fill([0, 4, 4, 0], [0, 0, 4, 4], fc=MUD, ec="none")
xx = np.linspace(0, 4, 81)
base = np.full_like(xx, 2.2)
for s in (0.4, 2.2):
    u = (xx - s) / 1.5
    base -= np.where((u > 0) & (u < 1), 0.8 * np.clip(u / 0.18, 0, 1) ** 0.6 * np.clip((1 - u) / 0.82, 0, 1), 0)
d.fill_between(xx, base, 4, color=SAND, lw=0)
d.plot(xx, base, color=INK, lw=1.5)
arrow(d, (0.6, 2.95), (2.6, 0), color=BLUE); d.text(2, 3.4, "flow", color=BLUE, ha="center", va="center")
d.text(2, 0.35, "mud", ha="center")
d.plot([0, 4, 4, 0, 0], [0, 0, 4, 4, 0], color=INK, lw=1)
fig.tight_layout()
save(fig)
