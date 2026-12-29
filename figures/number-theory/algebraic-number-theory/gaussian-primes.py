import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))
M = 12
split, inert, two = [], [], []
for a in range(-M, M+1):
    for b in range(-M, M+1):
        n = a*a + b*b
        if a*b == 0:
            m = abs(a+b)
            if prime(m) and m % 4 == 3: inert.append((a, b))
        elif n == 2: two.append((a, b))
        elif prime(n): split.append((a, b))
fig, ax = plt.subplots(figsize=(5, 5))
ax.axhline(0, color=INK, lw=.6); ax.axvline(0, color=INK, lw=.6)
ax.plot(*zip(*split), "o", color=BLUE, ms=5)
ax.plot(*zip(*inert), "s", color=RED, ms=7)
ax.plot(*zip(*two), "^", color=OCHRE, ms=7)
ax.set_aspect("equal")
ax.set_xticks(range(-12, 13, 4)); ax.set_yticks(range(-12, 13, 4))
ax.set_xlabel(r"$a$"); ax.set_ylabel(r"$b$")
save(fig)
