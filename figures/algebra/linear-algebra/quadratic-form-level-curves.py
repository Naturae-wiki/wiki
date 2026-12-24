"""Level curves of two quadratic forms in the plane.

Left: the positive definite form Q = 5x² + 4xy + 2y² (eigenvalues 6 and 1). The curve Q = 1 is an
ellipse with semi-axis 1/√6 along the eigenvector (2, 1) and 1 along (1, −2).
Right: the indefinite form Q = x² + 4xy + y² (eigenvalues 3 and −1). The curves Q = 1 and Q = −1
are hyperbolas, separated by the lines y = (−2 ± √3) x on which Q = 0.
Used by content/algebra/linear-algebra/quadratic-forms.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/quadratic-form-level-curves.py
"""
from math import cos, sin, sqrt, pi, cosh, sinh
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 370
SC = 110                       # pixels per unit
CX = (165, 495)                # pixel column of each origin
CY = 200                       # pixel row of both origins
R = 1.35                       # half-width of each plot, in units


def eig2(a, b, c):
    """Eigenvalues (larger first) and unit eigenvectors of [[a, b], [b, c]]."""
    m, d = (a + c) / 2, sqrt(((a - c) / 2) ** 2 + b * b)
    out = []
    for lam in (m + d, m - d):
        v = (b, lam - a) if abs(b) > 1e-12 else ((1, 0) if abs(lam - a) < 1e-12 else (0, 1))
        n = sqrt(v[0] ** 2 + v[1] ** 2)
        out.append((lam, (v[0] / n, v[1] / n)))
    return out


def P(k, x, y):
    return round(CX[k] + SC * x), round(CY - SC * y)


def poly(k, pts, **attr):
    a = " ".join(f'{key.replace("_", "-")}="{val}"' for key, val in attr.items())
    s = " ".join(f"{P(k, x, y)[0]},{P(k, x, y)[1]}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" {a}/>'


def inside(x, y):
    return abs(x) <= R and abs(y) <= R


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for k in (0, 1):
    (x0, y0), (x1, y1) = P(k, -R, 0), P(k, R, 0)
    (x2, y2), (x3, y3) = P(k, 0, -R), P(k, 0, R)
    out.append(f'<path d="M{x0} {y0}H{x1}M{x2} {y2}V{y3}" stroke="#bdb5aa" fill="none"/>')
    out.append(f'<text x="{x1 - 10}" y="{y0 + 16}" font-style="italic">x</text>')
    out.append(f'<text x="{x2 + 6}" y="{y3 + 10}" font-style="italic">y</text>')
    for t in (-1, 1):
        xt, yt = P(k, t, 0)
        out.append(f'<path d="M{xt} {yt - 3}v6" stroke="#bdb5aa"/>')
        out.append(f'<text x="{xt - 4}" y="{yt + 16}" font-size="11">{"−1" if t < 0 else "1"}</text>')

# --- left: ellipse ---
(l1, v1), (l2, v2) = eig2(5, 2, 2)
assert abs(l1 - 6) < 1e-12 and abs(l2 - 1) < 1e-12
a1, a2 = 1 / sqrt(l1), 1 / sqrt(l2)
ell = []
for i in range(73):
    t = 2 * pi * i / 72
    ell.append((a1 * cos(t) * v1[0] + a2 * sin(t) * v2[0], a1 * cos(t) * v1[1] + a2 * sin(t) * v2[1]))
out.append(poly(0, ell, stroke=BLUE, stroke_width=2.5))
for v, col, dash in ((v1, RED, "8 4"), (v2, GREEN, "3 3")):
    out.append(poly(0, [(-1.3 * v[0], -1.3 * v[1]), (1.3 * v[0], 1.3 * v[1])],
                    stroke=col, stroke_width=1.5, stroke_dasharray=dash))
s1 = (a1 * abs(v1[0]), a1 * abs(v1[1]))           # tip of the short semi-axis, along (2, 1)
s2 = (a2 * v2[0], a2 * v2[1]) if v2[1] < 0 else (-a2 * v2[0], -a2 * v2[1])  # along (1, -2)
for (x, y), col in ((s1, RED), (s2, GREEN)):
    px, py = P(0, x, y)
    out.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{col}"/>')
px, py = P(0, *s1)
px, py = P(0, 1.3 * v1[0], 1.3 * v1[1]) if v1[0] > 0 else P(0, -1.3 * v1[0], -1.3 * v1[1])
out.append(f'<text x="{px - 120}" y="{py - 10}" fill="{RED}">1/√6 along (2, 1)</text>')
px, py = P(0, *s2)
out.append(f'<text x="{px + 8}" y="{py + 4}" fill="{GREEN}">1 along (1, −2)</text>')
out.append(f'<text x="20" y="22">5<tspan font-style="italic">x</tspan>² + 4<tspan font-style="italic">xy</tspan>'
           f' + 2<tspan font-style="italic">y</tspan>² = 1</text>')
out.append('<text x="20" y="40" font-size="12">positive definite, eigenvalues 6 and 1</text>')

# --- right: hyperbolas Q = 3u² − v² = ±1 with u, v along (1, 1)/√2 and (1, −1)/√2 ---
(m1, w1), (m2, w2) = eig2(1, 2, 1)
assert abs(m1 - 3) < 1e-12 and abs(m2 + 1) < 1e-12
for level, col, dash in ((1, BLUE, ""), (-1, OCHRE, "6 3")):
    for sgn in (1, -1):
        pts = []
        for i in range(-120, 121):
            s = i / 120 * 3.2
            if level > 0:
                u, v = sgn * cosh(s) / sqrt(m1), sinh(s)
            else:
                u, v = sinh(s) / sqrt(m1), sgn * cosh(s)
            x, y = u * w1[0] + v * w2[0], u * w1[1] + v * w2[1]
            if inside(x, y):
                pts.append((x, y))
        attr = dict(stroke=col, stroke_width=2.5)
        if dash:
            attr["stroke_dasharray"] = dash
        out.append(poly(1, pts, **attr))
for slope in (-2 + sqrt(3), -2 - sqrt(3)):
    x = min(R, R / abs(slope))
    out.append(poly(1, [(-x, -slope * x), (x, slope * x)], stroke=INK, stroke_width=1.2,
                    stroke_dasharray="2 4"))
out.append(f'<text x="350" y="22"><tspan font-style="italic">x</tspan>² + 4<tspan font-style="italic">xy</tspan>'
           f' + <tspan font-style="italic">y</tspan>² = ±1</text>')
out.append('<text x="350" y="40" font-size="12">indefinite, eigenvalues 3 and −1</text>')
# legend
ly = 357
out.append(f'<path d="M350 {ly}h26" stroke="{BLUE}" stroke-width="2.5"/>'
           f'<text x="382" y="{ly + 4}" font-size="12">= +1</text>')
out.append(f'<path d="M430 {ly}h26" stroke="{OCHRE}" stroke-width="2.5" stroke-dasharray="6 3"/>'
           f'<text x="462" y="{ly + 4}" font-size="12">= −1</text>')
out.append(f'<path d="M510 {ly}h26" stroke="{INK}" stroke-width="1.2" stroke-dasharray="2 4"/>'
           f'<text x="542" y="{ly + 4}" font-size="12">= 0</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
