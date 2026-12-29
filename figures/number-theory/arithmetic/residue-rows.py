import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

primes = [3, 5, 7, 11, 13, 17, 19, 23]
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for row, p in enumerate(primes):
    squares = sorted({x * x % p for x in range(1, p)})
    others = [a for a in range(1, p) if a not in squares]
    for group, fill in ((squares, BLUE), (others, "white")):
        ax.plot([a - p / 2 for a in group], [-row] * len(group), "o", ms=10, mec=BLUE, mew=1, mfc=fill)
    for a in range(1, p):
        residue = pow(a, (p - 1) // 2, p) == 1
        ax.text(a - p / 2, -row, str(a), ha="center", va="center_baseline", fontsize=6.5,
                color="white" if residue else INK)
    ax.text(-12.3, -row, f"$p = {p}$", ha="right", va="center", color=RED if p % 4 == 1 else INK)
    ax.text(12.3, -row, rf"$\equiv {p % 4}$ (mod 4)", ha="left", va="center",
            color=RED if p % 4 == 1 else INK)
ax.set_xlim(-15.5, 17)
ax.set_ylim(-7.6, 0.6)
ax.axis("off")
save(fig)
