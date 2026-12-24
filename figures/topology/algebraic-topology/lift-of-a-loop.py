import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(7.5, 3.4))
t = np.linspace(0, 1, 181)
lift = 2 * t + 0.2 * np.sin(2 * np.pi * t)
other = 2 * t**2
th = np.linspace(0, 2 * np.pi, 91)
a.plot(np.cos(th), np.sin(th), color=INK, lw=1)
r = 1.12 + 0.55 * t
x, y = r * np.cos(2 * np.pi * lift), r * np.sin(2 * np.pi * lift)
a.plot(x, y, color=RED, lw=1.8)
i = 45
arrow(a, (x[i], y[i]), (x[i + 3] - x[i], y[i + 3] - y[i]), color=RED)
a.plot([1], [0], "o", color=INK, ms=5)
a.text(0.9, 0, "$1$", ha="right", va="center")
a.text(0, 0, "$S^1$", ha="center", va="center")
bare(a)
b.plot(t, lift, color=RED, lw=2)
b.plot(t, other, color=BLUE, lw=2)
for k in (0, 1, 2):
    b.axhline(k, color=INK, lw=0.6, ls=":")
b.set_yticks([0, 1, 2])
b.set_xticks([0, 0.5, 1])
b.set_xlabel("$t$")
b.set_ylabel("lift in $\\mathbb{R}$")
fig.tight_layout()
save(fig)
