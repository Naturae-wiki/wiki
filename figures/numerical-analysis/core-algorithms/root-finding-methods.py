"""Root finding for f(x) = x^2 - 2, whose positive root is sqrt(2).

(a) Newton's method as tangent lines, started at x0 = 2.5 so that the steps are visible:
    each tangent crosses zero at the next iterate, 2.5 -> 1.65 -> 1.431 -> 1.4143.
(b) Error |x_n - sqrt(2)| against the step n, on a logarithmic scale, for bisection on
    [1, 2], the secant method from x0 = 1, x1 = 2, and Newton's method from x0 = 1.5 (the
    page's example). For bisection the bound (b - a)/2^(n+1) halves each step, a straight
    line here, while the actual error jumps around below it; Newton's error is roughly
    squared at each step. Errors below 1e-16 reach the limit of double
    precision and are not plotted.
Used by content/numerical-analysis/core-algorithms/root-finding.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/root-finding-methods.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
ROOT = math.sqrt(2)
f = lambda x: x * x - 2
df = lambda x: 2 * x

W, H = 720, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def path(pts, colour, width=2, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.0f} {y:.0f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{da}/>')


# (a) Newton tangents
x0, x1, y0, y1 = 70, 330, 40, 250
XA, XB, YA, YB = 0.8, 2.6, -1.5, 5.0
sx = lambda v: x0 + (x1 - x0) * (v - XA) / (XB - XA)
sy = lambda v: y1 - (y1 - y0) * (v - YA) / (YB - YA)
text(200, 26, "(a) Newton steps for f(x) = x\u00b2 \u2212 2", size=13)
out.append(f'<line x1="{x0}" y1="{sy(0):.0f}" x2="{x1}" y2="{sy(0):.0f}" stroke="{INK}" stroke-width="1.2"/>')
out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" stroke-width="1.2"/>')
for v in (1, 1.5, 2, 2.5):
    out.append(f'<line x1="{sx(v):.0f}" y1="{sy(0):.0f}" x2="{sx(v):.0f}" y2="{sy(0) + 4:.0f}" stroke="{INK}"/>')
    text(sx(v), y1 + 18, f"{v:g}")
for v in (-1, 0, 1, 2, 3, 4, 5):
    out.append(f'<line x1="{x0 - 4}" y1="{sy(v):.0f}" x2="{x0}" y2="{sy(v):.0f}" stroke="{INK}"/>')
    text(x0 - 8, sy(v) + 4, f"{v:g}", anchor="end")
text(200, y1 + 38, "x", size=13)
path([(sx(XA + (XB - XA) * i / 40), sy(f(XA + (XB - XA) * i / 40))) for i in range(41)], BLUE, 2.5)
x, newton_a = 2.5, [2.5]
for n in range(3):
    xn = x - f(x) / df(x)
    out.append(f'<line x1="{sx(x):.0f}" y1="{sy(0):.0f}" x2="{sx(x):.0f}" y2="{sy(f(x)):.0f}" stroke="{INK}" '
               'stroke-width="1" stroke-dasharray="2 3"/>')
    path([(sx(x), sy(f(x))), (sx(xn), sy(0))], RED, 1.8, "6 3")
    out.append(f'<circle cx="{sx(x):.0f}" cy="{sy(f(x)):.0f}" r="3.5" fill="{RED}"/>')
    x = xn
    newton_a.append(x)
text(sx(2.5) + 6, sy(f(2.5)) + 4, "x\u2080 = 2.5", RED, 12, "start")
text(sx(newton_a[1]) + 4, sy(-0.45), f"x\u2081 = {newton_a[1]:.2f}", RED, 12, "start")
text(sx(newton_a[2]) - 8, sy(0.3), f"x\u2082 = {newton_a[2]:.3f}", RED, 12, "end")
text(sx(1.0), sy(4.3), "solid: f(x)", BLUE, 12, "start")
text(sx(1.0), sy(3.8), "dashed: tangent lines", RED, 12, "start")

# (b) convergence
x0, x1, y0, y1 = 450, 690, 40, 250
NMAX = 20
sx = lambda n: x0 + (x1 - x0) * n / NMAX
sy = lambda le: y1 - (y1 - y0) * (le + 16) / 16
text(570, 26, "(b) error against step", size=13)
out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for n in (0, 5, 10, 15, 20):
    out.append(f'<line x1="{sx(n):.0f}" y1="{y1}" x2="{sx(n):.0f}" y2="{y1 + 5}" stroke="{INK}"/>')
    text(sx(n), y1 + 19, str(n))
for le in (-16, -12, -8, -4, 0):
    out.append(f'<line x1="{x0 - 5}" y1="{sy(le):.0f}" x2="{x0}" y2="{sy(le):.0f}" stroke="{INK}"/>')
    text(x0 - 9, sy(le) + 4, f"1e{le}" if le else "1", anchor="end")
text(570, y1 + 40, "step n", size=13)
out.append(f'<text x="{x0 - 50}" y="145" fill="{INK}" font-size="13" text-anchor="middle" '
           f'transform="rotate(-90 {x0 - 50} 145)">error |x\u2099 \u2212 \u221a2|</text>')


def bisection(a, b, n):
    xs = []
    for _ in range(n):
        m = (a + b) / 2
        xs.append(m)
        a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)
    return xs


def secant(a, b, n):
    xs = [a, b]
    while len(xs) < n and f(xs[-1]) != f(xs[-2]):
        p, q = xs[-2], xs[-1]
        xs.append(q - f(q) * (q - p) / (f(q) - f(p)))
    return xs


def newton(x, n):
    xs = [x]
    for _ in range(n):
        x = x - f(x) / df(x)
        xs.append(x)
    return xs


series = {"bisection": (bisection(1.0, 2.0, NMAX + 1), OCHRE, None),
          "secant": (secant(1.0, 2.0, NMAX + 1), GREEN, "2 2"),
          "Newton": (newton(1.5, NMAX), RED, None)}
for name, (xs, colour, dash) in series.items():
    pts = []
    for n, v in enumerate(xs[:NMAX + 1]):     # stop at the double-precision floor
        e = abs(v - ROOT)
        if e < 1e-16:
            break
        pts.append((sx(n), sy(math.log10(e))))
    if name != "bisection":                      # bisection errors jump around: dots only
        path(pts, colour, 2, dash)
    for x, y in pts:
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.8" fill="{colour}"/>')
bound = [(sx(n), sy(math.log10(1.0 / 2 ** (n + 1)))) for n in (0, NMAX)]   # (b - a)/2^(n+1)
path(bound, OCHRE, 1.5, "5 3")
text(sx(8), sy(-8), "bisection: dots", OCHRE, 12, "start")
text(sx(8), sy(-8) + 15, "dashed: bound (b \u2212 a)/2\u207f\u207a\u00b9", OCHRE, 12, "start")
text(sx(6.6), sy(-12.5), "secant", GREEN, 12, "start")
text(sx(3.3), sy(-13.5), "Newton", RED, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print("newton from 2.5:", newton_a)
    for name, (xs, _, _) in series.items():
        print(name, [f"{abs(v - ROOT):.1e}" for v in xs[:8]])
