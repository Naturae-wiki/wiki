import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from itertools import permutations

def mul(a, b):
    return tuple(a[b[i]] for i in range(4))

def inv(a):
    return tuple(sorted(range(4), key=lambda i: a[i]))

def cycle(g):  # name of a 3-cycle, starting from its smallest moved letter
    i = min(k for k in range(4) if g[k] != k)
    return "(" + " ".join(str(k + 1) for k in (i, g[i], g[g[i]])) + ")"

e = (0, 1, 2, 3)
P = {}  # P[i]: the two 3-cycles fixing the letter i
for g in permutations(range(4)):
    if g != e and mul(g, mul(g, g)) == e:
        P.setdefault(next(k for k in range(4) if g[k] == k), []).append(g)
cols = [RED, BLUE, GREEN, OCHRE]
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 4))
for i, t in enumerate(np.deg2rad([135, 45, -45, -135])):
    d = np.array([np.cos(t), np.sin(t)])
    s = np.linspace(0, 2 * np.pi, 80)
    u, v = 1.25 + 1.55 * np.cos(s), 0.78 * np.sin(s)
    a.fill(u * d[0] - v * d[1], u * d[1] + v * d[0], fc=cols[i], alpha=0.13)
    a.plot(u * d[0] - v * d[1], u * d[1] + v * d[0], color=cols[i], lw=1.4)
    for k, g in enumerate(P[i]):
        a.text(1.62 * d[0], 1.62 * d[1] + 0.21 - 0.42 * k, cycle(g), ha="center", va="center", fontsize=10)
    a.text(3.15 * d[0], 3.15 * d[1], f"$P_{i + 1}$", ha="center", va="center", color=cols[i])
a.text(0, 0, "$e$", ha="center", va="center")
bare(a)
c = (1, 2, 0, 3)  # the cycle (1 2 3)
target = {i: next(k for k in P if mul(c, mul(P[i][0], inv(c))) in P[k]) for i in P}
pos = {0: (-1.2, -0.6), 1: (0, 1.4), 2: (1.2, -0.6), 3: (3.2, 0.1)}
for i, (x, y) in pos.items():
    b.add_patch(plt.Circle((x, y), 0.42, fc="white", ec=cols[i], lw=1.6, zorder=3))
    b.text(x, y, f"$P_{i + 1}$", ha="center", va="center", color=cols[i], zorder=4)
    j = target[i]
    if j != i:
        p, q = np.array(pos[i]), np.array(pos[j])
        u = (q - p) / np.linalg.norm(q - p)
        arrow(b, p + 0.5 * u, (q - p) - u, lw=1.5)
    else:
        b.annotate("", xy=(x + 0.2, y + 0.42), xytext=(x - 0.2, y + 0.42),
                   arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5, connectionstyle="arc3,rad=-2.2"))
b.text(0, -1.7, "orbit of size 3", ha="center")
b.text(3.2, -1.7, "fixed", ha="center")
b.set_xlim(-1.9, 4)
b.set_ylim(-2.1, 2.3)
bare(b)
save(fig)
