import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.4, 5))
N = 5
for d in range(-4, 5):
    pts = [(a, a - d) for a in range(N + 1) if 0 <= a - d <= N]
    c = RED if d < 0 else (INK if d == 0 else BLUE)
    x, y = zip(*pts)
    ax.plot([x[0], x[-1] + 0.35], [y[0], y[-1] + 0.35], color=c, lw=1.4)
    ax.plot(x, y, "o", color=c, ms=6)
    ax.text(x[-1] + 0.6, y[-1] + 0.6, f"${d}$", color=c, ha="center", va="center")
ax.set_xticks(range(N + 1))
ax.set_yticks(range(N + 1))
ax.set_xlabel("first number $a$")
ax.set_ylabel("second number $b$")
ax.set_xlim(-0.4, N + 1)
ax.set_ylim(-0.4, N + 1)
ax.set_aspect("equal")
save(fig)
