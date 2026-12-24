"""The 't Hooft-Polyakov monopole.

Left: directions of the scalar triplet in the plane through the centre (hedgehog), arrow length
proportional to its size for lambda = 0. Right: scalar profile H and gauge profile K against
xi = m_W r. For lambda = 0 (dashed) H = coth(xi) - 1/xi and K = xi/sinh(xi); for m_H = m_W (solid)
the two field equations are solved numerically.
Used by content/quantum-field-theory/non-perturbative-solutions/magnetic-monopoles.md.

Writes a small hand-built SVG next to this script (numpy and scipy needed).
"""
from math import cos, pi, sin, sinh, tanh
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 310
CX, CY = 150, 150
X0, X1, Y0, Y1, XMAX = 370, 640, 256, 24, 8.0


def h_bps(x):
    return 1 / tanh(x) - 1 / x if x > 1e-3 else x / 3


def k_bps(x):
    return x / sinh(x) if x > 1e-3 else 1.0


def solve(beta):
    """beta = lambda/g^2 = m_H^2 / (2 m_W^2)."""
    x = np.linspace(1e-3, 20, 1500)
    k, h = np.array([k_bps(t) for t in x]), np.array([h_bps(t) for t in x])

    def rhs(t, y):
        K, dK, Q, dQ = y
        return np.array([dK, K * (K * K - 1) / t ** 2 + Q * Q * K, dQ,
                         -2 * dQ / t + 2 * K * K * Q / t ** 2 + beta * Q * (Q * Q - 1)])

    s = solve_bvp(rhs, lambda a, b: np.array([a[0] - 1, a[2], b[0], b[2] - 1]), x,
                  np.array([k, np.gradient(k, x), h, np.gradient(h, x)]), tol=1e-5, max_nodes=50000)
    assert s.status == 0
    return s.sol


def px(x):
    return X0 + x / XMAX * (X1 - X0)


def py(y):
    return Y0 - y / 1.08 * (Y0 - Y1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<circle cx="{CX}" cy="{CY}" r="28" stroke-dasharray="3 3"/>']
arrows = ""
for xi, n in ((1.0, 6), (2.3, 12), (3.9, 18)):
    r, size = 28 * xi, 25 * h_bps(xi)
    for j in range(n):
        a = 2 * pi * (j + 0.5) / n
        c, s = cos(a), -sin(a)
        x, y = CX + r * c, CY + r * s
        tx, ty = x + size * c, y + size * s
        b = min(5.0, size * .5)
        arrows += (f"M{x:.1f} {y:.1f}L{tx:.1f} {ty:.1f}"
                   f"M{tx - b * c - .5 * b * s:.1f} {ty - b * s + .5 * b * c:.1f}L{tx:.1f} {ty:.1f}"
                   f"L{tx - b * c + .5 * b * s:.1f} {ty - b * s - .5 * b * c:.1f}")
out.append(f'<path d="{arrows}" stroke="{RED}" stroke-width="1.5"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}"/><path d="' + "".join(f"M{px(i):.1f} {Y0}v4" for i in range(0, 9, 2))
           + "".join(f"M{X0} {py(i / 4):.1f}h-4" for i in range(5)) + '"/>')
grid = [0.02] + [i / 5 for i in range(1, 41)]
sol = solve(0.5)
for f, g, c in ((h_bps, lambda t: sol(t)[2], RED), (k_bps, lambda t: sol(t)[0], BLUE)):
    for fun, d in ((f, ' stroke-dasharray="6 4"'), (g, "")):
        out.append('<polyline points="' + " ".join(f"{px(t):.1f},{py(float(fun(t))):.1f}" for t in grid)
                   + f'" stroke="{c}" stroke-width="2"{d}/>')
out.append(f'<path d="M500 158h30"/><path d="M500 178h30" stroke-dasharray="6 4"/></g>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="2.5"/>')
out.append(f'<text x="538" y="162">{it("m")}<tspan font-size="9" dy="3">H</tspan><tspan dy="-3"> = </tspan>{it("m")}<tspan font-size="9" dy="3">W</tspan></text>')
out.append(f'<text x="538" y="182">{it("λ")} = 0</text>')
out.append(f'<text x="{px(2.9):.1f}" y="{py(.88):.1f}" fill="{RED}" text-anchor="middle">{it("H")}</text>')
out.append(f'<text x="{px(4.0):.1f}" y="{py(.17):.1f}" fill="{BLUE}">{it("K")}</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX - 115}" y="300" text-anchor="start">radius of the dashed circle: 1/{it("m")}<tspan font-size="9" dy="3">W</tspan></text>')
out.append("".join(f'<text x="{px(i):.1f}" y="{Y0 + 17}">{i}</text>' for i in range(0, 9, 2)))
out.append(f'<text x="450" y="{Y0 + 38}" text-anchor="start">distance {it("ξ")} = {it("m")}<tspan font-size="9" dy="3">W</tspan><tspan dy="-3"> {it("r")}</tspan></text>')
out.append(f'<text transform="translate(326 140) rotate(-90)">profile functions</text></g>')
out.append('<g text-anchor="end">' + "".join(f'<text x="{X0 - 7}" y="{py(i / 4) + 4:.1f}">{i / 4:g}</text>' for i in range(5)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
