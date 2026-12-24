"""Coulomb scattering of an electron by an ion, and which impact parameters matter.

(a) Orbits integrated with the Runge-Kutta method in units b0 = v = 1, where the acceleration is
-r / |r|^3; impact parameters 1, 2, 4 and 8. The deflection is 2 atan(b0 / b).
(b) Friction from each interval of ln(b): (b / b0)^2 / (1 + (b / b0)^2) up to the Debye length,
at lambda_D / b0 = 6.4e5 (n = 1e16 m^-3, T = 3e4 K). Its integral is ln(Lambda).
Used by content/plasma-physics/kinetic-theory-of-plasmas/plasma-collisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/kinetic-theory-of-plasmas/coulomb-scattering-impact-parameters.py
"""
from math import atan, atan2, degrees, hypot, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
LAMBDA = 6.4e5


def deriv(s):
    x, y, u, w = s
    r3 = hypot(x, y) ** 3
    return u, w, -x / r3, -y / r3


def orbit(b, start, stop, dt=0.01):
    """Path of an electron arriving along +x at height b; ends when it leaves the window."""
    s, path = (-start, b, 1.0, 0.0), [(-start, b)]
    for i in range(1, 200000):
        k1 = deriv(s)
        k2 = deriv([a + dt / 2 * k for a, k in zip(s, k1)])
        k3 = deriv([a + dt / 2 * k for a, k in zip(s, k2)])
        k4 = deriv([a + dt * k for a, k in zip(s, k3)])
        s = [a + dt / 6 * (p + 2 * q + 2 * r + t) for a, p, q, r, t in zip(s, k1, k2, k3, k4)]
        if i % 25 == 0:
            path.append((s[0], s[1]))
        if s[0] > stop or s[1] < -stop:
            break
    return path, degrees(-atan2(s[3], s[2]))


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


SC = 13.5                      # (a) pixels per b0
def ax(x): return 150 + SC * x
def ay(y): return 172 - SC * y


X0, X1, Y0, Y1 = 400, 660, 258, 60
def bx(d): return X0 + (d + 2) / 9 * (X1 - X0)     # (b) d = log10(b / b0), from -2 to 7
def by(v): return Y0 - v / 1.2 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

out.append(text(8, 20, "(a) Electrons passing an ion", "start"))
for b, dash in ((8, ""), (4, "8 3"), (2, "4 3"), (1, "")):
    path, angle = orbit(b, 400, 9.5)
    print(f"b = {b} b0: computed {angle:.1f} deg, formula {2 * degrees(atan(1 / b)):.1f} deg")
    pts = [(x, y) for x, y in path if x > -9.2]
    p = " ".join(f"{ax(x):.1f},{ay(y):.1f}" for x, y in pts)
    color = RED if b == 1 else BLUE
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
    (xa, ya), (xb, yb) = pts[-4], pts[-1]
    n = hypot(xb - xa, yb - ya)
    c, s = (xb - xa) / n, -(yb - ya) / n     # direction on the page (y downwards)
    tx, ty = ax(xb), ay(yb)
    out.append(f'<path d="M{tx + 7 * c:.1f} {ty + 7 * s:.1f}L{tx - 4 * c - 5 * s:.1f} {ty - 4 * s + 5 * c:.1f}'
               f'L{tx - 4 * c + 5 * s:.1f} {ty - 4 * s - 5 * c:.1f}Z" fill="{color}"/>')
    out.append(text(ax(-9), ay(b) + (19 if b == 1 else -7), f"b = {b} b₀" if b > 1 else "b = b₀", "start", color))
    out.append(text(tx + 12, ty + 5, f"{2 * degrees(atan(1 / b)):.0f}°", "start", color))
out.append(f'<circle cx="{ax(0)}" cy="{ay(0)}" r="5.5" fill="{INK}"/>' + text(ax(0) - 10, ay(0) + 18, "ion", "end"))

out.append(text(352, 20, "(b) Friction from each distance", "start"))
ds = [-2 + i / 10 * 0.5 for i in range(81)]
dmax = log10(LAMBDA)
curve = [(d, 1 / (1 + 10 ** (-2 * d))) for d in ds] + [(dmax, 1.0)]
p = "L".join(f"{bx(d):.1f} {by(v):.1f}" for d, v in curve)
out.append(f'<path d="M{bx(-2):.1f} {Y0}L{p}V{Y0}Z" fill="{BLUE}" fill-opacity="0.15"/>')
out.append(f'<path d="M{p}V{Y0}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
sup = {-2: "10⁻²", 0: "1", 2: "10²", 4: "10⁴", 6: "10⁶"}
for d, s in sup.items():
    out.append(f'<path d="M{bx(d):.1f} {Y0}v4" stroke="{INK}"/>' + text(bx(d), Y0 + 19, s))
for v in (0, 1):
    out.append(f'<path d="M{X0} {by(v):.1f}h-4" stroke="{INK}"/>' + text(X0 - 8, by(v) + 4, v, "end"))
out.append(text(bx(dmax) - 2, by(1) - 9, "Debye length", "end"))
out.append(text(bx(2.9), by(0.52), "area = ln Λ = 13.4"))
out.append(text(bx(2.5), Y0 + 44, "impact parameter / b₀"))
out.append(text(0, 0, "contribution per unit of ln b", extra=f' transform="translate(368 {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
