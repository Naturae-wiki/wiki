"""Partial sums of a Frobenius series against the exact solution.

The equation 2x y'' + y' + y = 0 has indicial roots 0 and 1/2. The root 0 gives the series
y1 = sum_n (-1)^n (2x)^n / (2n)!, which is cos(sqrt(2x)). The figure shows the exact solution and
the partial sums with 3, 6 and 9 terms; each follows the exact curve further out before it
breaks away, because the series converges for every x (there is no other singular point).
Used by content/differential-equations/ordinary-differential-equations/frobenius-method.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/frobenius-partial-sums.py
"""
from math import cos, sqrt, factorial
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
X0, X1, YT, YB = 60, 630, 30, 250     # plot box in pixels
XMAX, YMAX = 30.0, 1.5                # x from 0 to XMAX, y from -YMAX to YMAX
SUMS = [(3, RED, "6 4"), (6, BLUE, "2 3"), (9, GREEN, "9 3 2 3")]


def exact(x):
    return cos(sqrt(2 * x))


def partial(x, n_terms):
    return sum((-1) ** n * (2 * x) ** n / factorial(2 * n) for n in range(n_terms))


def px(x):
    return round(X0 + (X1 - X0) * x / XMAX)


def py(y):
    return round((YT + YB) / 2 - (YB - YT) / 2 * y / YMAX)


def curve(f):
    """Polyline pieces of f, cut where the curve leaves the plot box."""
    pieces, cur = [], []
    for i in range(301):
        x = XMAX * i / 300
        y = f(x)
        if abs(y) <= YMAX:
            cur.append(f"{px(x)},{py(y)}")
        elif cur:
            pieces.append(cur)
            cur = []
            break
    if cur:
        pieces.append(cur)
    return [" ".join(c) for c in pieces]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{X0} {YT}V{YB}M{X0} {py(0)}H{X1}" stroke="{INK}" fill="none"/>')
ticks = "".join(f"M{px(x)} {py(0)}v4" for x in range(0, 31, 5))
ticks += "".join(f"M{X0} {py(y / 2)}h-4" for y in range(-3, 4))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for pts in curve(exact):
    out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
for n, col, dash in SUMS:
    for pts in curve(lambda x: partial(x, n)):
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" '
                   f'stroke-dasharray="{dash}"/>')
for x in range(5, 31, 5):
    out.append(f'<text x="{px(x)}" y="{py(0) + 17}" text-anchor="middle">{x}</text>')
for y in range(-3, 4):
    out.append(f'<text x="{X0 - 8}" y="{py(y / 2) + 4}" text-anchor="end">{str(y / 2).replace("-", "−")}</text>')
out.append(f'<text x="{X1 + 8}" y="{py(0) + 4}">x</text>')
out.append(f'<text transform="translate(18 {(YT + YB) // 2}) rotate(-90)" text-anchor="middle">y₁(x)</text>')
# legend
LX, LY = 400, 262
items = [("exact cos√(2x)", INK, "", 2.5)] + [(f"{n} terms", c, d, 2) for n, c, d in SUMS]
for i, (lab, col, dash, sw) in enumerate(items):
    x = 70 + 150 * i
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {LY + 22}h30" stroke="{col}" stroke-width="{sw}"{st}/>')
    out.append(f'<text x="{x + 36}" y="{LY + 26}">{lab}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
