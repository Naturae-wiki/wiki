import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.8, 4.6))
t = np.linspace(0.45, 1.05, 80)
ax.plot(t, np.cos(t), color=BLUE)
ax.plot(t, t, color=INK, lw=1.2)
x, px, py = 1.0, [1.0], [0.47]
for _ in range(9):
    y = np.cos(x)
    px += [x, y]
    py += [y, y]
    x = y
ax.plot(px, py, color=RED, lw=1.2)
r = 1.0
for _ in range(200):
    r = np.cos(r)
ax.plot([r], [r], "o", color=RED, ms=4)
ax.text(0.47, 0.92, r"$y=\cos x$", color=BLUE)
ax.text(0.92, 0.99, r"$y=x$", color=INK, ha="right")
ax.set_xlim(0.45, 1.05)
ax.set_ylim(0.47, 1.05)
ax.set_xticks([np.cos(1), r, np.cos(np.cos(1)), 1], ["$x_1$", "$x^*$", "$x_2$", "$x_0$"])
ax.set_yticks([0.6, 0.8, 1.0])
ax.set_aspect("equal")
save(fig)
