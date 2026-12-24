"""Karnaugh map of the prime digit detector with don't-cares and its two groups, and a unit-delay
simulation of the glitch of (not b)c + bd when b falls. Used by combinational-circuits."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(780, 350)
GRAY = [0, 1, 3, 2]
PRIMES = {2, 3, 5, 7}
X, Y, W = 80, 82, 60
d.text(X + 2 * W, 18, "f = 1 for prime digits", bold=True)
d.text(X + 2 * W, 42, "cd", bold=True)
d.text(24, Y + 2 * W, "ab", bold=True)
for i, g in enumerate(GRAY):
    d.text(X + i * W + W / 2, Y - 18, f"{g:02b}", mono=True)
    d.text(X - 24, Y + i * W + W / 2, f"{g:02b}", mono=True)
    for j, h in enumerate(GRAY):
        n = 4 * g + h
        v = "–" if n > 9 else int(n in PRIMES)
        x, y = X + j * W, Y + i * W
        d.box(x, y, W, W, stroke=GREY, lw=1)
        d.text(x + W / 2, y + W / 2, v, size=18, bold=v == 1)
        d.text(x + W - 11, y + W - 15, n, size=12, color=GREY, anchor="end")


def signal(x, y, s, bar, color=INK, bold=False, anchor="start"):
    """Text whose first letter carries an overline if bar is set, drawn as a line."""
    w = 8.5 * len(s)
    x0 = x if anchor == "start" else x - w
    d.text(x0, y, s, color=color, bold=bold, anchor="start")
    if bar:
        d.line([(x0 + .5, y - 9), (x0 + 8, y - 9)], color=color, lw=1.6)


def group(test):
    """Rows and columns (positions on the map) of the cells where test(a, b, c, d) holds."""
    cells = [(i, j) for i, g in enumerate(GRAY) for j, h in enumerate(GRAY)
             if test(g >> 1, g & 1, h >> 1, h & 1)]
    return sorted({i for i, _ in cells}), sorted({j for _, j in cells})


rows, cols = group(lambda a, b, c, e: b and e)
d.box(X + cols[0] * W + 7, Y + rows[0] * W + 7, len(cols) * W - 14, len(rows) * W - 14, stroke=BLUE, lw=2.5, r=10)
rows, cols = group(lambda a, b, c, e: not b and c)
assert rows == [0, 3]
x0, x1 = X + cols[0] * W + 7, X + (cols[-1] + 1) * W - 7
top, bot = Y, Y + 4 * W
d.shapes.append(f'<path d="M{x0} {top - 6} V{top + W - 7} H{x1} V{top - 6} M{x0} {bot + 6} V{bot - W + 7} H{x1} '
                f'V{bot + 6}" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 4"/>')
signal(X + 4 * W + 8, Y + W / 2, "bc", True, RED, True)
signal(X + 4 * W + 8, Y + 3.5 * W, "bc", True, RED, True)
d.text(X + 4 * W + 8, Y + 2 * W, "bd", color=BLUE, bold=True, anchor="start")

# unit-delay simulation: every gate output at time t uses its inputs at time t - 1
T, FALL = 8, 2
b = [1 if t < FALL else 0 for t in range(T)]
nb, p, q, f = [0], [0], [1], [1]
for t in range(1, T):
    nb.append(1 - b[t - 1])
    p.append(nb[t - 1])
    q.append(b[t - 1])
    f.append(p[t - 1] | q[t - 1])
X2, U = 470, 36
d.text(X2 + T * U / 2 - 10, 18, "b falls while c = d = 1", bold=True)
for r, (name, bar, s) in enumerate((("b", 0, b), ("b", 1, nb), ("bc", 1, p), ("bd", 0, q), ("f", 0, f))):
    y = 78 + r * 52
    pts = []
    for t, v in enumerate(s):
        pts += [(X2 + t * U, y - 26 * v), (X2 + (t + 1) * U, y - 26 * v)]
    d.line(pts, color=RED if name == "f" else INK, lw=2.2)
    signal(X2 - 14, y - 13, name, bar, anchor="end", bold=name == "f")
for t in range(T + 1):
    d.line([(X2 + t * U, 44), (X2 + t * U, 294)], color="#d8d2c8", lw=.8, dash="2 3")
    d.text(X2 + t * U, 306, t, size=12)
d.text(X2 + T * U / 2, 328, "time in gate delays", size=13)
g = f.index(0)
d.text(X2 + (g + 1.3) * U, 78 + 4 * 52 - 6, "glitch", size=13, color=RED, anchor="start")
d.save(__file__)
