import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save


def curve(t):
    return np.array([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t)])


# parameters of the self-crossings: nearest pairs on a grid, refined by Newton's method
grid = np.linspace(0, 2 * np.pi, 240, endpoint=False)
P = curve(grid)
found = set()
for i in range(240):
    for j in range(i + 12, min(240, i + 229)):
        if np.hypot(*(P[:, i] - P[:, j])) < .12:
            s = np.array([grid[i], grid[j]])
            for _ in range(20):
                e = 1e-6
                J = np.array([(curve(s[0] + e) - curve(s[0])) / e, -(curve(s[1] + e) - curve(s[1])) / e]).T
                s = s - np.linalg.solve(J, curve(s[0]) - curve(s[1]))
            found.add(tuple(np.round(np.sort(s % (2 * np.pi)), 4)))
params = sorted(x for s in found for x in s)
assert len(found) == 3 and len(params) == 6
under = params[::2]  # alternating diagram: every second passage is below

fig, (l, r) = plt.subplots(1, 2, figsize=(7, 3.3))
gap = 0.1
for k, col in enumerate((RED, BLUE, GREEN)):
    a, b = under[k], under[(k + 1) % 3] + (2 * np.pi if k == 2 else 0)
    l.plot(*curve(np.linspace(a + gap, b - gap, 90)), color=col, lw=4)
    q = curve((a + b) / 2)
    l.text(*(q * (1 + .6 / np.hypot(*q)) if np.hypot(*q) > 2 else q * .3), "$" + "xyz"[k] + "$",
           ha="center", va="center", fontsize=14, color=col)
# lemniscate: it crosses itself at t = pi/2 (over) and 3 pi/2 (under)
t = np.linspace(-np.pi / 2 + .14, 3 * np.pi / 2 - .14, 180)
r.plot(2 * np.cos(t), 1.12 * np.sin(2 * t), color=OCHRE, lw=4)
r.text(0, -1.0, "$x$", ha="center", fontsize=14, color=OCHRE)
l.set_xlim(-3.9, 3.9); l.set_ylim(-3.9, 3.9)
r.set_xlim(-2.4, 2.4); r.set_ylim(-2.2, 2.2)
bare(l); bare(r)
save(fig)
