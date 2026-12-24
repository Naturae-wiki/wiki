import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

N = 5
order = sorted(((a, b) for a in range(N) for b in range(N)), key=lambda t: (max(t), t))
fig, ax = plt.subplots(figsize=(4.8, 4.8))
colors = [INK, OCHRE, GREEN, BLUE, RED]
for k, (a, b) in enumerate(order):
    ax.text(a, b, str(k), ha="center", va="center", color=colors[max(a, b)])
for m in range(N - 1):
    e = m + 0.5
    ax.plot([-0.5, e, e], [e, e, -0.5], color=INK, lw=0.9, alpha=0.5)
ax.set_xticks(range(N))
ax.set_yticks(range(N))
ax.set_xlabel(r"first coordinate $\alpha$")
ax.set_ylabel(r"second coordinate $\beta$")
ax.set_xlim(-0.5, N - 0.5)
ax.set_ylim(-0.5, N - 0.5)
ax.set_aspect("equal")
save(fig)
