import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def primes_to(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.flatnonzero(s)
P = primes_to(10**6)

x = np.logspace(2, 6, 120)
tot = np.searchsorted(P, x, side="right")
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.axhline(.25, color=INK, lw=.8, ls="--")
for d, c, ls in ((1, RED, "-"), (3, BLUE, "--"), (7, GREEN, "-."), (9, OCHRE, ":")):
    ax.plot(x, np.searchsorted(P[P % 10 == d], x, side="right")/tot, color=c, ls=ls, lw=1.6, label=f"ends in {d}")
ax.set_xscale("log"); ax.set_xlim(100, 1e6); ax.set_ylim(.15, .35)
ax.set_xlabel(r"$x$"); ax.set_ylabel("share of primes")
ax.legend(ncol=2, loc="upper right")
save(fig)
