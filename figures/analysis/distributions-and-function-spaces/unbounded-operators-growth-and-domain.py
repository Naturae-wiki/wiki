"""What makes an operator unbounded, and why it then needs a domain.

Left: ||A f_n|| / ||f_n|| on L2(0, pi) with f_n = sin(nx), for A = d/dx (ratio n) and for
multiplication by cos x (never above 1). Right: psi^2 and (x psi)^2 for psi = (1 + x^2)^(-1/2):
the first has area pi, the second tends to 1 and has infinite area.
Used by content/analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/unbounded-operators-growth-and-domain.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 285
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def num(v):
    """Number as a label, with a real minus sign."""
    return f"{v:g}".replace("-", "−")


def lx(n):
    return 50 + 27 * n


def ly(r):
    return 230 - 19.5 * r


def ratio(op, n, steps=4000):
    """||op(f_n)|| / ||f_n|| by the midpoint rule on (0, pi)."""
    xs = [(i + 0.5) * pi / steps for i in range(steps)]
    return sqrt(sum(op(n, x) ** 2 for x in xs) / sum(sin(n * x) ** 2 for x in xs))


# --- Left: growth of the ratio ---
path(f"M{lx(0)} 35V230H{lx(9.4):.1f}")
for n in (1, 3, 5, 7, 9):
    path(f"M{lx(n)} 230v4")
    text(lx(n), 247, str(n))
for r in (0, 1, 3, 5, 7, 9):
    path(f"M{lx(0)} {ly(r):.1f}h-4")
    text(lx(0) - 8, ly(r) + 4, str(r), "end")
path(f"M{lx(0)} {ly(1)}H{lx(9.3):.1f}", BLUE, 1, "5 3")
for n in range(1, 10):
    out.append(f'<circle cx="{lx(n)}" cy="{ly(ratio(lambda n, x: n * cos(n * x), n)):.1f}" r="4" fill="{RED}"/>')
    r = ratio(lambda n, x: cos(x) * sin(n * x), n)
    out.append(f'<rect x="{lx(n) - 3.5}" y="{ly(r) - 3.5:.1f}" width="7" height="7" fill="{BLUE}"/>')
text(lx(5) - 8, ly(6.1), "derivative: no limit", "end", RED)
text(lx(9.3), ly(1) - 24, "multiplication by cos x:", "end", BLUE)
text(lx(9.3), ly(1) - 9, "never above its norm, 1", "end", BLUE)
text(lx(4.7), 270, "n, for the function sin nx")
text(lx(4.7), 20, "how much the operator stretches")


# --- Right: a vector outside the domain of x ---
def rx(x):
    return 505 + 21.5 * x


def ry(v):
    return 230 - 150 * v


xs = frange(-6, 6, 96)
for f, color, dash, op in ((lambda x: x * x / (1 + x * x), RED, "7 4", "0.13"), (lambda x: 1 / (1 + x * x), BLUE, "", "0.25")):
    d = poly([(rx(x), ry(f(x))) for x in xs])
    path(d + f"V230H{rx(-6):.1f}Z", "none", 0, fill=color, opacity=op)
    path(d, color, 2, dash)
path(f"M{rx(-6):.1f} 230H{rx(6) + 14:.1f}l-6 -3m6 3l-6 3M{rx(0)} 230V60")
path(f"M{rx(-6):.1f} {ry(1)}H{rx(6):.1f}", INK, 1, "2 3")
for x in (-5, 0, 5):
    path(f"M{rx(x):.1f} 230v4")
    text(rx(x), 247, num(x))
text(rx(-6) - 5, ry(1) + 4, "1", "end")
text(rx(0), 270, it("x"))
text(rx(0), 20, "a state that x cannot act on")
path(f"M{rx(-6):.1f} 47h26", BLUE, 2)
text(rx(-6) + 32, 51, f"|{it('ψ')}|², area {it('π')}", "start", BLUE)
path(f"M{rx(-0.2):.1f} 47h26", RED, 2, "7 4")
text(rx(-0.2) + 32, 51, f"|{it('xψ')}|², infinite area", "start", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
