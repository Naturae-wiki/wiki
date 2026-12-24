"""Partial sums of the alternating harmonic series and of two greedy rearrangements."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

N = 50


def greedy(L):
    """Next unused 1/odd while the sum is at most L, otherwise next unused -1/even."""
    odd, even, s, out = 1, 2, 0.0, []
    for _ in range(N):
        if s <= L:
            s += 1 / odd
            odd += 2
        else:
            s -= 1 / even
            even += 2
        out.append(s)
    return out


k = np.arange(1, N + 1)
fig, ax = plt.subplots(figsize=(6.6, 3.8))
for y, lim, col, lab in [(greedy(1.5), 1.5, RED, "aimed at 1.5"),
                         (np.cumsum((-1.0) ** (k + 1) / k), np.log(2), INK, r"usual order: $\ln 2$"),
                         (greedy(0.3), 0.3, BLUE, "aimed at 0.3")]:
    ax.axhline(lim, color=col, lw=0.9, ls="--")
    ax.plot(k, y, "o-", color=col, ms=2.5, lw=1)
    ax.text(N + 1.5, lim, lab, color=col, va="center")
ax.set(xlim=(0, N + 1), ylim=(0, 1.7), xlabel="number of terms", ylabel="partial sum")
save(fig)
