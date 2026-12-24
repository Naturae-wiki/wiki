"""How an uncertainty passes through a function, and when the tangent line is good enough.

The function is y = 1/x with x = 1. The input x has a Gaussian distribution (drawn below the
curve) of standard deviation 0.08 (left panel) and 0.25 (right panel). On the left axis of each
panel: the exact distribution of y, p(1/y)/y^2 (solid, shaded), and the Gaussian given by the
tangent line at x = 1 (dashed).
Used by content/experimental-methods/measurement-and-uncertainty/error-propagation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
X0, X1, Y0, Y1 = 0.35, 1.75, 0.2, 2.2   # range of both plots
SIDE = 225                               # width of a plot


def gauss(v, u):
    """Gaussian of mean 1 and standard deviation u, scaled to height 1 at its peak."""
    return exp(-((v - 1) / u) ** 2 / 2)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for left, u in ((75, 0.08), (405, 0.25)):
    def px(x):
        return left + (x - X0) / (X1 - X0) * SIDE

    def py(y):
        return 290 - (y - Y0) / (Y1 - Y0) * 250

    def line(pts, style):
        s = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        return f'<polyline points="{s}" {style}/>'

    o.append(f'<text x="{left + SIDE / 2}" y="22" text-anchor="middle">'
             f'uncertainty of x: {100 * u:.0f}%</text>')
    # interval of one standard deviation, carried from x to y along the curve
    for x in (1 - u, 1 + u):
        o.append(f'<path d="M{px(x):.1f} 290V{py(1 / x):.1f}H{left}" fill="none" stroke="{INK}" '
                 'stroke-width="0.8" stroke-dasharray="2 3"/>')
    n = 60
    xs = [X0 + (X1 - X0) * i / n for i in range(n + 1)]
    o.append(line([(px(x), 290 - 45 * gauss(x, u)) for x in xs],
                  f'fill="{INK}" fill-opacity="0.15" stroke="{INK}"'))
    ys = [Y0 + (Y1 - Y0) * i / 80 for i in range(81)]
    o.append(line([(left + 45 * gauss(1 / y, u) / y**2, py(y)) for y in ys],
                  f'fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="2"'))
    o.append(line([(left + 45 * gauss(y, u), py(y)) for y in ys],
                  f'fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"'))
    o.append(line([(px(x), py(1 / x)) for x in xs if 1 / x <= Y1],
                  f'fill="none" stroke="{BLUE}" stroke-width="2.2"'))
    o.append(f'<path d="M{px(X0):.1f} {py(2 - X0):.1f}L{px(X1):.1f} {py(2 - X1):.1f}" '
             f'stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 3"/>')
    o.append(f'<circle cx="{px(1):.1f}" cy="{py(1):.1f}" r="4" fill="{INK}"/>')
    ticks = "".join(f"M{px(t):.1f} 290v5" for t in (0.5, 1, 1.5))
    ticks += "".join(f"M{left} {py(t):.1f}h-5" for t in (0.5, 1, 1.5, 2))
    o.append(f'<path d="M{left} 40V290H{left + SIDE}{ticks}" fill="none" stroke="{INK}"/>')
    for t in (0.5, 1, 1.5):
        o.append(f'<text x="{px(t):.1f}" y="310" text-anchor="middle">{t:g}</text>')
    for t in (0.5, 1, 1.5, 2):
        o.append(f'<text x="{left - 9}" y="{py(t) + 5:.1f}" text-anchor="end">{t:g}</text>')
    o.append(f'<text x="{left + SIDE / 2}" y="334" text-anchor="middle">measured quantity x</text>')
    o.append(f'<text x="{px(0.8):.1f}" y="{py(1.78):.1f}" fill="{BLUE}">curve y = 1/x (solid)</text>')
    o.append(f'<text x="{px(0.8):.1f}" y="{py(1.62):.1f}" fill="{RED}">tangent (dashed)</text>')
o.append('<text transform="translate(26 165) rotate(-90)" text-anchor="middle">result y</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
