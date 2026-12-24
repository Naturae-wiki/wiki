import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 4.6))
sizes = [0]
for _ in range(5):
    sizes.append(2 ** sizes[-1])
half = lambda y: 0.45 * y
ax.plot([-half(6.9), 0, half(6.9)], [6.9, 0, 6.9], color=INK, lw=2)
for n, s in enumerate(sizes):
    ax.plot([-half(n), half(n)], [n, n], color=BLUE, lw=1.8)
    ax.text(-half(n) - 0.25, n, f"$V_{n}$", ha="right", va="center")
    ax.text(half(n) + 0.25, n, str(s), ha="left", va="center")
ax.plot([-half(6.4), half(6.4)], [6.4, 6.4], color=RED, lw=2)
ax.text(-half(6.4) - 0.25, 6.4, r"$V_\omega$", ha="right", va="center", color=RED)
ax.text(half(6.4) + 0.25, 6.4, "infinite", ha="left", va="center", color=RED)
ax.text(0, 5.65, r"$\cdots$", ha="center", va="center", rotation=90)
ax.set_xlim(-4.6, 5.2)
ax.set_ylim(-0.4, 7.1)
bare(ax)
save(fig)
