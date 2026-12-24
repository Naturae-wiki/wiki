"""Level curves of u = x³ − 3xy² and v = 3x²y − y³, the real and imaginary parts of z³.

The curves u = c (blue, solid) and v = c (red, dashed) are drawn for c = 0, ±0.4, ±1.2, ±2.4
in the square |x|, |y| ≤ 1.4. Each family is traced exactly as the preimage of a straight line
under w = z³: u = c is the set of cube roots of c + it, v = c the set of cube roots of t + ic.
At the point (1, 0.25) the two gradients ∇u = (u_x, u_y) and ∇v = (v_x, v_y) = (−u_y, u_x)
are drawn: the Cauchy-Riemann equations make them equal in length and perpendicular, so the
two families cross at right angles everywhere except at z = 0, where the derivative 3z² vanishes.
Used by content/analysis/complex-analysis/cauchy-riemann-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/cube-level-curves.py
"""
import cmath
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 600, 380
BOX = 1.4                                   # plotted square |x|, |y| <= BOX
LEVELS = [0.0, 0.4, -0.4, 1.2, -1.2, 2.4, -2.4]
P = (1.0, 0.25)                             # point where the gradients are drawn
X0, Y0, S = 190, 190, 120                   # pixel of z = 0, pixels per unit
GSCALE = 0.12                               # gradient arrows: plot units per unit of gradient


def pix(x, y):
    return round(X0 + S * x), round(Y0 - S * y)


def roots(w, prev):
    """The three cube roots of w, ordered to continue the previous triple smoothly."""
    r = abs(w) ** (1 / 3)
    base = [r * cmath.exp(1j * (cmath.phase(w) + 2 * math.pi * k) / 3) for k in range(3)]
    if prev is None:
        return base
    return [min(base, key=lambda z: abs(z - p)) for p in prev]


def branches(line):
    """Cube roots of the points of a line in the w-plane, as three continuous polylines."""
    tri, prev = [[], [], []], None
    for w in line:
        prev = roots(w, prev)
        for k in range(3):
            tri[k].append(prev[k])
    return tri


def clipped(curve):
    """Split a polyline into the runs that lie inside the plotted square."""
    runs, run = [], []
    for z in curve:
        if abs(z.real) <= BOX and abs(z.imag) <= BOX:
            run.append(pix(z.real, z.imag))
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    # keep only points at least 9 px apart (and the last one) to keep the file small
    out = []
    for r in runs:
        kept = [r[0]]
        for q in r[1:-1]:
            if math.dist(q, kept[-1]) >= 9:
                kept.append(q)
        kept.append(r[-1])
        if len(kept) > 1:
            out.append(kept)
    return out


def num(a):
    """Two decimals with a proper minus sign."""
    return f"{a:.2f}".replace("-", "−")


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def arrow(xa, ya, xb, yb, color):
    d = complex(xb - xa, yb - ya)
    u = d / abs(d)
    h1 = complex(xb, yb) - 9 * u * cmath.exp(0.45j)
    h2 = complex(xb, yb) - 9 * u * cmath.exp(-0.45j)
    return (f'<path d="M{xa} {ya}L{xb} {yb}M{round(h1.real)} {round(h1.imag)}L{xb} {yb}'
            f'L{round(h2.real)} {round(h2.imag)}" stroke="{color}" stroke-width="2.5" fill="none"/>')


# Parameter t along each straight line, denser near t = 0 where the roots move fastest.
T = [math.copysign(3.0 * (k / 24) ** 2, k) for k in range(-24, 25)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">', '<g fill="none">']
xa, ya = pix(-BOX, -BOX)
xb, yb = pix(BOX, BOX)
out.append(f'<rect x="{xa}" y="{yb}" width="{xb - xa}" height="{ya - yb}" stroke="{INK}"/>')
out.append(f'<path d="M{xa} {Y0}H{xb}M{X0} {ya}V{yb}" stroke="{INK}" stroke-width="0.6" '
           f'stroke-dasharray="2 3"/>')
for c in LEVELS:
    wide = 2 if c == 0 else 1.3
    for kind, color, dash in (("u", BLUE, ""), ("v", RED, ' stroke-dasharray="6 4"')):
        # u = c: w = c + it;  v = c: w = t + ic.  A tiny offset keeps the line off w = 0.
        cc = c if c else 1e-9
        line = [complex(cc, t) if kind == "u" else complex(t, cc) for t in T]
        for curve in branches(line):
            for run in clipped(curve):
                pts = " ".join(f"{x},{y}" for x, y in run)
                out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="{wide}"{dash}/>')
out.append("</g>")

# Gradients at P.
x, y = P
gu = (3 * x * x - 3 * y * y, -6 * x * y)
gv = (6 * x * y, 3 * x * x - 3 * y * y)
px, py = pix(x, y)
for g, color in ((gu, OCHRE), (gv, GREEN)):
    qx, qy = pix(x + GSCALE * g[0], y + GSCALE * g[1])
    out.append(arrow(px, py, qx, qy, color))
out.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{INK}"/>')
dot = round(gu[0] * gv[0] + gu[1] * gv[1], 9) + 0.0
ux, uy = pix(x + GSCALE * gu[0], y + GSCALE * gu[1])
vx, vy = pix(x + GSCALE * gv[0], y + GSCALE * gv[1])
out.append(f'<text x="{ux - 14}" y="{uy + 22}">∇{it("u")}</text>')
out.append(f'<text x="{vx + 6}" y="{vy + 4}">∇{it("v")}</text>')

# Legend and readout on the right.
L = 380
out += [
    f'<text x="{xb + 6}" y="{Y0 + 4}">{it("x")}</text>',
    f'<text x="{X0 - 4}" y="{yb - 6}">{it("y")}</text>',
    f'<path d="M{L} 50h30" stroke="{BLUE}" stroke-width="1.5"/>',
    f'<text x="{L + 38}" y="54">{it("u")} = {it("x")}³ − 3{it("x")}{it("y")}² = const</text>',
    f'<path d="M{L} 72h30" stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 4"/>',
    f'<text x="{L + 38}" y="76">{it("v")} = 3{it("x")}²{it("y")} − {it("y")}³ = const</text>',
    f'<text x="{L}" y="104">levels: 0 (thick), ±0.4, ±1.2, ±2.4</text>',
    f'<text x="{L}" y="140">at the dot ({x:g}, {y:g}):</text>',
    f'<text x="{L}" y="160">∇{it("u")} = ({num(gu[0])}, {num(gu[1])})</text>',
    f'<text x="{L}" y="180">∇{it("v")} = ({gv[0]:.2f}, {gv[1]:.2f})</text>',
    f'<text x="{L}" y="200">∇{it("u")} · ∇{it("v")} = {dot:g}</text>',
    f'<text x="{L}" y="220">|∇{it("u")}| = |∇{it("v")}| = {math.hypot(*gu):.2f} = |{it("f")}′({it("z")})|</text>',
    f'<text x="{L}" y="256">∂{it("u")}/∂{it("x")} = ∂{it("v")}/∂{it("y")}, ∂{it("u")}/∂{it("y")} = −∂{it("v")}/∂{it("x")}:</text>',
    f'<text x="{L}" y="274">the families cross at 90°,</text>',
    f'<text x="{L}" y="292">except at {it("z")} = 0 where {it("f")}′ = 0</text>',
]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
