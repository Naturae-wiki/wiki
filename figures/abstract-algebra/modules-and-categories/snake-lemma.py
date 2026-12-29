import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# snake lemma: kernels on top, cokernels below, connecting map in red
fig, ax = plt.subplots(figsize=(6.4, 5.0))
X = [0, 2, 4]
rows = {3: [r"$\ker\,\alpha$", r"$\ker\,\beta$", r"$\ker\,\gamma$"], 2: ["$A$", "$B$", "$C$"],
        1: ["$A'$", "$B'$", "$C'$"], 0: [r"$\mathrm{coker}\,\alpha$", r"$\mathrm{coker}\,\beta$", r"$\mathrm{coker}\,\gamma$"]}


def link(p, q, a, b, color=INK):
    """Arrow from p to q, shortened by a at the start and b at the end."""
    d = np.subtract(q, p)
    u = d / np.hypot(*d)
    arrow(ax, np.add(p, a * u), d - (a + b) * u, color=color, lw=1.3)


for y, names in rows.items():
    col = BLUE if y in (0, 3) else INK
    w = {3: 0.45, 2: 0.25, 1: 0.27, 0: 0.62}[y]
    for x, s in zip(X, names):
        ax.text(x, y, s, ha="center", va="center", fontsize=15, color=col)
    for i in (0, 1):
        link((X[i], y), (X[i + 1], y), w, w, col)
for x, s in zip(X, (r"$\alpha$", r"$\beta$", r"$\gamma$")):
    for y in (3, 2, 1):
        link((x, y), (x, y - 1), 0.22, 0.22)
    ax.text(x + (0.18 if x else -0.18), 1.65, s, ha="center", va="center", fontsize=14)
for x, y, s in ((1, 2.17, "$f$"), (3, 2.17, "$g$"), (1, 1.2, "$f'$"), (3, 1.2, "$g'$")):
    ax.text(x, y, s, ha="center", va="center", fontsize=13)
ax.text(5.2, 2, "$0$", ha="center", va="center", fontsize=15)
link((4, 2), (5.2, 2), 0.25, 0.18)
ax.text(-1.2, 1, "$0$", ha="center", va="center", fontsize=15)
link((-1.2, 1), (0, 1), 0.18, 0.27)
# the snake: out to the right, back between the rows, round to the lower left
t = np.linspace(0, np.pi / 2, 12)
r = 0.35
xs = np.concatenate([[4.5], 5.6 - r + r * np.sin(t), 5.6 - r + r * np.cos(t),
                     -1.6 + r - r * np.sin(t), -1.6 + r - r * np.cos(t)])
ys = np.concatenate([[3], 3 - r + r * np.cos(t), 1.42 + r - r * np.sin(t),
                     1.42 - r + r * np.cos(t), r - r * np.sin(t)])
ax.plot(xs, ys, color=RED, lw=2)
arrow(ax, (xs[-1] - 0.02, ys[-1]), (-0.64 - xs[-1], 0), color=RED)
ax.text(5.82, 2.3, r"$\delta$", color=RED, fontsize=16, ha="center", va="center")
ax.set_xlim(-1.9, 6.1)
ax.set_ylim(-0.3, 3.3)
ax.axis("off")
save(fig)
