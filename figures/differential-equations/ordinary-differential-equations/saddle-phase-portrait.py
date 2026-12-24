"""Phase portrait of the page's example, ẋ1 = x2, ẋ2 = x1, a saddle point at the origin.

The eigenvector lines are drawn straight: along (1, 1) (eigenvalue +1, ochre) solutions run
outward as e^t, along (1, −1) (eigenvalue −1, green, dashed) they run inward as e^−t. Every
other solution c1·e^t(1, 1) + c2·e^−t(1, −1) keeps x1² − x2² = 4·c1·c2 fixed, so it moves on
a hyperbola (thin lines, arrows give the direction of time). The solution of the page,
x1 = 2 cosh t, x2 = 2 sinh t, is the thick red branch x1² − x2² = 4 from t = 0 to t = 1.3,
with markers at t = 0, (2, 0), and at t = 1, (3.086, 2.350), computed by the script.
Used by content/differential-equations/ordinary-differential-equations/linear-systems-of-odes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/saddle-phase-portrait.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 380
BOX = 4.0                         # plotted square |x1|, |x2| <= BOX
X0, Y0, S = 190, 190, 42          # pixel of the origin, pixels per unit
LEVELS = [1, 4, 9]                # |x1² − x2²| of the thin hyperbolas
T_END = 1.3                       # the highlighted solution is drawn for 0 <= t <= T_END


def pix(x1, x2):
    return round(X0 + S * x1), round(Y0 - S * x2)


def solution(t):
    """The page's solution with x1(0) = 2, x2(0) = 0."""
    return 2 * math.cosh(t), 2 * math.sinh(t)


def inside(p):
    return abs(p[0]) <= BOX and abs(p[1]) <= BOX


def polyline(points, color, width, dash=""):
    pts = " ".join("%d,%d" % pix(*p) for p in points if inside(p))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}" fill="none"{style}/>'


def head(p, d, color, size=9):
    """Arrowhead at point p (plane units) pointing along direction d (plane units)."""
    x, y = pix(*p)
    n = math.hypot(*d)
    ux, uy = d[0] / n, -d[1] / n                      # screen direction (y down)
    pts = []
    for a in (0.45, -0.45):
        c, s = math.cos(a), math.sin(a)
        pts.append((round(x - size * (c * ux - s * uy)), round(y - size * (s * ux + c * uy))))
    return (f'<path d="M{pts[0][0]} {pts[0][1]}L{x} {y}L{pts[1][0]} {pts[1][1]}" '
            f'stroke="{color}" stroke-width="2" fill="none"/>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


S_RANGE = [k / 10 for k in range(-25, 26)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']
a, b = pix(-BOX, -BOX), pix(BOX, BOX)
ticks = "".join(f"M{pix(k, 0)[0]} {Y0}v4M{X0} {pix(0, k)[1]}h-4" for k in range(-4, 5) if k)
out.append(f'<path d="M{a[0]} {Y0}H{b[0]}M{X0} {a[1]}V{b[1]}{ticks}" stroke="{INK}" fill="none"/>')

# Thin hyperbolas, four branches per level, each with an arrow at s = 0.7 (time runs with s).
for k in LEVELS:
    r = math.sqrt(k)
    for sx, sy, swap in ((1, 1, False), (-1, -1, False), (1, 1, True), (-1, -1, True)):
        if swap:     # x2² − x1² = k: x1 = r sinh s, x2 = r cosh s
            pts = [(sx * r * math.sinh(s), sy * r * math.cosh(s)) for s in S_RANGE]
            p, d = (sx * r * math.sinh(.7), sy * r * math.cosh(.7)), (sx * math.cosh(.7), sy * math.sinh(.7))
        else:        # x1² − x2² = k: x1 = r cosh s, x2 = r sinh s
            pts = [(sx * r * math.cosh(s), sy * r * math.sinh(s)) for s in S_RANGE]
            p, d = (sx * r * math.cosh(.7), sy * r * math.sinh(.7)), (sx * math.sinh(.7), sy * math.cosh(.7))
        out.append(polyline(pts, BLUE, 1.1))
        if inside(p):
            out.append(head(p, d, BLUE, 7))

# Eigenvector lines with arrows: outward on (1, 1), inward on (1, −1).
out.append(polyline([(-BOX, -BOX), (BOX, BOX)], OCHRE, 2))
out.append(polyline([(-BOX, BOX), (BOX, -BOX)], GREEN, 2, "7 4"))
for sgn in (1, -1):
    out.append(head((sgn * 2.6, sgn * 2.6), (sgn, sgn), OCHRE))
    out.append(head((sgn * 1.6, -sgn * 1.6), (-sgn, sgn), GREEN))

# The page's solution.
sol = [solution(T_END * k / 40) for k in range(41)]
out.append(polyline(sol, RED, 3.2))
out.append(head(sol[-1], (sol[-1][1], sol[-1][0]), RED, 11))
for t, shape in ((0, "circle"), (1, "square")):
    x, y = pix(*solution(t))
    if shape == "circle":
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{RED}"/>')
    else:
        out.append(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{RED}"/>')

# Axis labels.
out.append(f'<text x="{b[0] + 6}" y="{Y0 + 4}">{it("x")}₁</text>')
out.append(f'<text x="{X0 + 6}" y="{b[1] + 4}">{it("x")}₂</text>')
for k in (-4, -2, 2, 4):
    out.append(f'<text x="{pix(k, 0)[0] - 4}" y="{Y0 + 17}">{str(k).replace("-", "−")}</text>')
    out.append(f'<text x="{X0 - 22}" y="{pix(0, k)[1] + 4}">{str(k).replace("-", "−")}</text>')

# Readout.
L = 400
x1, x2 = solution(1)
out += [
    f'<path d="M{L} 40h26" stroke="{OCHRE}" stroke-width="2"/>',
    f'<text x="{L + 34}" y="44">λ = +1, eigenvector (1, 1)</text>',
    f'<path d="M{L} 64h26" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 4"/>',
    f'<text x="{L + 34}" y="68">λ = −1, eigenvector (1, −1)</text>',
    f'<path d="M{L} 88h26" stroke="{BLUE}" stroke-width="1.1"/>',
    f'<text x="{L + 34}" y="92">{it("x")}₁² − {it("x")}₂² = const</text>',
    f'<path d="M{L} 112h26" stroke="{RED}" stroke-width="3.2"/>',
    f'<text x="{L + 34}" y="116">{it("x")}₁ = 2 cosh {it("t")}, {it("x")}₂ = 2 sinh {it("t")}</text>',
    f'<circle cx="{L + 13}" cy="140" r="5" fill="{RED}"/>',
    f'<text x="{L + 34}" y="144">{it("t")} = 0: (2, 0)</text>',
    f'<rect x="{L + 8}" y="159" width="10" height="10" fill="{RED}"/>',
    f'<text x="{L + 34}" y="168">{it("t")} = 1: ({x1:.3f}, {x2:.3f})</text>',
    f'<text x="{L}" y="210">saddle: solutions come in along</text>',
    f'<text x="{L}" y="228">(1, −1), leave along (1, 1)</text>',
    f'<text x="{L}" y="246">and run off to infinity, except</text>',
    f'<text x="{L}" y="264">those that start on the green line</text>',
]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
