"""Bending of light in the Schwarzschild metric, lengths in units of the Schwarzschild radius r_s.

Left: exact light ray with closest approach r0 = 7 r_s, integrated from u'' + u = (3/2) r_s u^2,
u = 1/r, with its two asymptotes, the impact parameter b = r0/sqrt(1 - r_s/r0) and the deflection.
Right: exact deflection, from the integral of dphi = du/sqrt(1/b^2 - u^2 + r_s u^3), and the
first-order formula 2 r_s/b, against b. The exact one diverges at b = (3 sqrt 3/2) r_s.
Used by content/relativity/solutions/gravitational-light-deflection.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/light-ray-bending.py
"""
from math import cos, degrees, pi, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
XC, YC, S = 178, 262, 21    # left panel: pixel of the mass, pixels per r_s
R0 = 7.0
X_MAX = 7.4                 # half width of the left panel, r_s


def impact(r0):
    return r0 / sqrt(1 - 1 / r0)


def deflection(r0, n=4000):
    """Exact deflection in radians for closest approach r0 (midpoint rule, u = (1 - x^2)/r0)."""
    b, total = impact(r0), 0.0
    for i in range(n):
        x = (i + 0.5) / n
        u = (1 - x * x) / r0
        total += 2 * x / r0 / sqrt(1 / b**2 - u * u + u**3) / n
    return 2 * total - pi


def ray():
    """Points (x, y) of half of the ray, from the closest approach outwards."""
    u, v, f, h, pts = 1 / R0, 0.0, 0.0, 0.01, []
    while u > 0:
        x, y = sin(f) / u, cos(f) / u
        if x > X_MAX:
            break
        pts.append((x, y))
        a = 1.5 * u * u - u          # second-order (midpoint) step
        um, vm = u + h / 2 * v, v + h / 2 * a
        u, v, f = u + h * vm, v + h * (1.5 * um * um - um), f + h
    return pts


def px(x):
    return XC + S * x


def py(y):
    return YC - S * y


def rx(b):
    return 420 + b / 20 * 235


def ry(d):
    return 262 - d / 120 * 215


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def poly(pts, color, extra=""):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2.2"{extra}/>')


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: the ray ---
alpha, b = deflection(R0), impact(R0)
top, slope = b / cos(alpha / 2), tan(alpha / 2)
half = ray()[::6]
pts = [(-x, y) for x, y in reversed(half)] + half[1:]
for s in (-1, 1):                    # asymptotes, continued beyond their crossing
    out.append(f'<path d="M{px(-s * X_MAX):.1f} {py(top + slope * X_MAX):.1f}L{px(s * X_MAX):.1f} '
               f'{py(top - slope * X_MAX):.1f}" stroke="{INK}" stroke-dasharray="5 4"/>')
out.append(poly([(px(x), py(y)) for x, y in pts], RED))
x, y = pts[-1]
out.append(f'<path d="M{px(x):.1f} {py(y):.1f}l-11 2.6l1.6 -8.6z" fill="{RED}"/>')
out.append(f'<circle cx="{XC}" cy="{YC}" r="{S}" fill="{INK}"/>')
fx, fy = -b * sin(alpha / 2), b * cos(alpha / 2)   # foot of the perpendicular on the left asymptote
out.append(f'<path d="M{XC} {YC}L{px(fx):.1f} {py(fy):.1f}" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(text(px(fx / 2) - 10, py(fy / 2), it("b"), END + f' fill="{BLUE}"'))
out.append(f'<path d="M{XC} {YC}V{py(R0):.1f}" stroke="{BLUE}" stroke-dasharray="2 4" stroke-width="1.8"/>')
out.append(text(XC + 9, py(R0 / 2), f'{it("r")}<tspan font-size="10" dy="3">0</tspan>', f' fill="{BLUE}"'))
q = 5.2                              # radius of the arc that marks the deflection
a0, a1 = alpha / 2, -alpha / 2
out.append(f'<path d="M{px(q * cos(a0)):.1f} {py(top + q * sin(a0)):.1f}A{q * S:.1f} {q * S:.1f} 0 0 1 '
           f'{px(q * cos(a1)):.1f} {py(top + q * sin(a1)):.1f}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(text(px(q) + 9, py(top) + 5, "α", f' fill="{BLUE}"'))
out.append(text(px(-X_MAX) - 4, py(top + slope * X_MAX) - 8, "apparent direction"))
out.append(text(px(-X_MAX) - 4, py(top - slope * X_MAX) + 24, "from the star"))
out.append(text(px(X_MAX) + 4, py(top - slope * X_MAX) + 40, "to the observer", END))
out.append(text(XC, YC + 42, "mass", MID))
# --- right: deflection against b ---
out.append(f'<path d="M{rx(0)} {ry(0)}H{rx(20)}M{rx(0)} {ry(0)}V{ry(120):.0f}" stroke="{INK}" fill="none"/>')
for v in range(0, 121, 30):
    out.append(f'<path d="M{rx(0)} {ry(v):.1f}h-4" stroke="{INK}"/>' + text(rx(0) - 8, ry(v) + 5, f"{v}°", END))
for v in range(0, 21, 5):
    out.append(f'<path d="M{rx(v):.1f} {ry(0)}v4" stroke="{INK}"/>' + text(rx(v), ry(0) + 19, str(v), MID))
bc = 1.5 * sqrt(3)
out.append(f'<path d="M{rx(bc):.1f} {ry(0)}V{ry(120):.0f}" stroke="{INK}" stroke-dasharray="3 4"/>')
r0s = [2.055 * (20 / 2.055) ** (i / 30) for i in range(31)]
ex = [(impact(r), degrees(deflection(r))) for r in r0s]
out.append(poly([(rx(v), ry(d)) for v, d in ex if d <= 120 and v <= 20], RED))
bs = [bc + (20 - bc) * (i / 30) ** 2 for i in range(31)]
out.append(poly([(rx(v), ry(degrees(2 / v))) for v in bs], BLUE, ' stroke-dasharray="8 4"'))
out.append(f'<path d="M560 66h28" stroke="{RED}" stroke-width="2.2"/>' + text(596, 71, "exact"))
out.append(f'<path d="M560 90h28" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="8 4"/>')
out.append(text(596, 95, f'4{it("GM")}/{it("c")}²{it("b")}'))
out.append(text(rx(0) - 8, 24, "deflection α"))
out.append(text(rx(10), ry(0) + 42, f'{it("b")}/{it("r")}<tspan font-size="10" dy="3">s</tspan>', MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"alpha = {degrees(alpha):.2f} deg, b = {b:.3f}, check r0 = 10: {deflection(10):.6f}")
