import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.2, 4.2))
R, r, e = 1.4, 0.6, np.radians(14)


def sector(a0, a1, color):
    a = np.linspace(a0, a1, 80)
    x = np.r_[(R + r) * np.cos(a), (R - r) * np.cos(a[::-1])]
    y = np.r_[(R + r) * np.sin(a), (R - r) * np.sin(a[::-1])]
    ax.fill(x, y, color=color, alpha=0.3, lw=0)


sector(-e, np.pi + e, RED)
sector(np.pi - e, 2 * np.pi + e, BLUE)
t = np.linspace(0, 2 * np.pi, 121)
for q in (R - r, R + r):
    ax.plot(q * np.cos(t), q * np.sin(t), color=INK, lw=1.5)
for s, name in ((-1, "$z_1$"), (1, "$z_2$")):
    ax.plot([s * (R - r), s * (R + r)], [0, 0], color=INK, lw=2)
    ax.text(s * (R + r + 0.25), 0, name, ha="center", va="center")
ax.text(0, R, "$U$", color=RED, ha="center", va="center")
ax.text(0, -R, "$V$", color=BLUE, ha="center", va="center")
bare(ax)
save(fig)
