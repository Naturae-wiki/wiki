import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# each system: (a, b, c) stands for a x + b y = c
systems = [((1, 1, 3), (1, -1, 1), "one solution"),
           ((1, 1, 3), (1, 1, 1), "no solution"),
           ((1, 1, 3), (2, 2, 6), "infinitely many")]
x = np.array([-1.0, 4.0])
fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.1))
for k, (ax, (p, q, name)) in enumerate(zip(axes, systems)):
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    ax.plot(x, (p[2] - p[0] * x) / p[1], color=BLUE, lw=5 if k == 2 else 2, alpha=0.5 if k == 2 else 1)
    ax.plot(x, (q[2] - q[0] * x) / q[1], color=RED, lw=2, ls="--" if k == 2 else "-")
    if k == 0:
        s = np.linalg.solve([p[:2], q[:2]], [p[2], q[2]])
        ax.plot(*s, "o", color=INK, ms=7)
        ax.text(s[0] + 0.35, s[1] - 0.12, f"({s[0]:.0f}, {s[1]:.0f})", va="center")
    bare(ax)
    ax.set_xlim(-1, 4)
    ax.set_ylim(-1.4, 4)
    ax.text(1.5, -1.9, name, ha="center", va="top")
save(fig)
