import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.8))
# (start, end, colour) of the arrows on each edge; a pair is glued along its arrows
left, right = ((0, 0), (0, 1)), ((1, 0), (1, 1))
bottom, top = ((0, 0), (1, 0)), ((0, 1), (1, 1))
rev = lambda e: (e[1], e[0])
D = [
    ("cylinder", [(left, RED), (right, RED)]),
    ("torus", [(left, RED), (right, RED), (bottom, BLUE), (top, BLUE)]),
    ("projective plane", [(left, RED), (rev(right), RED), (bottom, BLUE), (rev(top), BLUE)]),
]
corners = [
    {(0, 0): GREEN, (1, 0): GREEN, (0, 1): OCHRE, (1, 1): OCHRE},
    {c: GREEN for c in [(0, 0), (1, 0), (0, 1), (1, 1)]},
    {(0, 0): GREEN, (1, 1): GREEN, (1, 0): OCHRE, (0, 1): OCHRE},
]
for ax, (name, edges), cs in zip(axs, D, corners):
    ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=OCHRE, alpha=0.1, lw=0)
    ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=INK, lw=1.2)
    for (p, q), c in edges:
        p, q = np.array(p, float), np.array(q, float)
        ax.plot(*np.c_[p, q], color=c, lw=2.5)
        arrow(ax, p + 0.45 * (q - p), 0.15 * (q - p), color=c, lw=2.5, mutation_scale=20)
    for p, c in cs.items():
        ax.plot(*p, "o", color=c, ms=8)
    ax.text(0.5, -0.17, name, ha="center", va="center")
    ax.set_xlim(-0.12, 1.12)
    ax.set_ylim(-0.27, 1.1)
    bare(ax)
save(fig)
