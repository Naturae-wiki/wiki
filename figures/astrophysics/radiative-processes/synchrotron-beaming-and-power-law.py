"""Synchrotron emission: why the observer sees pulses, and how a power law arises.

Left: a relativistic electron circling a magnetic field (out of the page) emits into a narrow
forward cone; only the short arc whose cones include the observer's direction is seen.
Right: spectra F(x) of electrons in ten equal steps of log(gamma), with numbers
following N(gamma) ~ gamma^-2.5 (thin), and their sum (thick), compared with the slope -0.75.
Used by content/astrophysics/radiative-processes/astrophysical-synchrotron-emission.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/radiative-processes/synchrotron-beaming-and-power-law.py
"""
from math import cos, cosh, exp, log10, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 680, 340
P = 2.5


def f_sync(x):
    """F(x) = x * integral of K_5/3 from x to infinity, by the trapezoidal rule."""
    dt = 0.05
    total = 0.0
    for i in range(400):
        t = i * dt
        if x * cosh(t) > 700:
            break
        total += (0.5 if i == 0 else 1) * exp(-x * cosh(t)) * cosh(5 * t / 3) / cosh(t)
    return x * total * dt


def arrow(x0, y0, x1, y1, color, dash=""):
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a, b = x1 - 10 * ux, y1 - 10 * uy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.1f} {y0:.1f}L{a:.1f} {b:.1f}" stroke="{color}" stroke-width="1.8"{d}/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {a - 4 * uy:.1f},{b + 4 * ux:.1f} '
            f'{a + 4 * uy:.1f},{b - 4 * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: orbit (counter-clockwise for a negative charge with B out of the page) ---
CX, CY, R, HALF = 125, 195, 85, radians(9)
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>')


def place(deg):
    a = radians(deg)
    return CX + R * cos(a), CY - R * sin(a), -sin(a), -cos(a)   # position, velocity (pixel frame)


for deg in (-90, -20, 50, 120, 190):
    x, y, vx, vy = place(deg)
    seen = deg == -90
    size = 100 if seen else 62
    c, s = cos(HALF), sin(HALF)
    p1 = (x + size * (vx * c - vy * s), y + size * (vy * c + vx * s))
    p2 = (x + size * (vx * c + vy * s), y + size * (vy * c - vx * s))
    out.append(f'<polygon points="{x:.1f},{y:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
               f'fill="{OCHRE if seen else "none"}" fill-opacity="0.6" stroke="{OCHRE}"/>')
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{BLUE}"/>')
xa, ya, *_ = place(-90 - 9)
xb, yb, *_ = place(-90 + 9)
out.append(f'<path d="M{xa:.1f} {ya:.1f}A{R} {R} 0 0 0 {xb:.1f} {yb:.1f}" stroke="{RED}" stroke-width="5" fill="none"/>')
out.append(arrow(CX + 108, CY + R, CX + 158, CY + R, INK))
out.append(f'<text x="{CX + 88}" y="{CY + R + 30}">to observer</text>')
out.append(f'<text x="{CX}" y="{CY + R + 30}" text-anchor="middle" fill="{RED}">visible arc</text>')
out.append(f'<circle cx="{CX - 14}" cy="{CY}" r="7" fill="none" stroke="{INK}"/><circle cx="{CX - 14}" cy="{CY}" r="2"/>'
           f'<text x="{CX - 1}" y="{CY + 5}">field</text>')
out.append('<text x="12" y="16">one electron: a lighthouse</text>')

# --- Right: sum of single-electron spectra ---
X0, X1, Y0, Y1 = 372, 664, 285, 30
LX, LY = (-1.5, 5.0), (-4.6, 1.0)


def px(v):
    return X0 + (v - LX[0]) / (LX[1] - LX[0]) * (X1 - X0)


def py(v):
    return Y0 - (v - LY[0]) / (LY[1] - LY[0]) * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(k):.1f} {Y0}v5" for k in range(-1, 6))
           + "".join(f"M{X0} {py(k):.1f}h-5" for k in range(-4, 2)) + f'" stroke="{INK}" fill="none"/>')
GAMMAS = [10 ** (i / 4) for i in range(10)]
xs = [LX[0] + 0.1 * i for i in range(66)]
total = [0.0] * len(xs)
for g in GAMMAS:
    pts = []
    for i, lx in enumerate(xs):
        v = g ** (1 - P) * f_sync(10**lx / g**2)
        total[i] += v
        if v > 0 and log10(v) >= LY[0]:
            pts.append(f"{px(lx):.0f},{py(log10(v)):.0f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="1"/>')
pts = [f"{px(lx):.1f},{py(log10(v)):.1f}" for lx, v in zip(xs, total) if v > 0 and log10(v) >= LY[0]]
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="3"/>')
i1 = min(range(len(xs)), key=lambda i: abs(xs[i] - 2))
y1 = log10(total[i1]) + 0.35
out.append(f'<path d="M{px(0.6):.1f} {py(y1 + 1.4 * 0.75):.1f}L{px(3.6):.1f} {py(y1 - 1.6 * 0.75):.1f}" '
           f'stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<text x="{px(2.3):.0f}" y="{py(y1 + 0.05):.0f}">slope −0.75</text>')
out.append(f'<text x="{px(4.3):.0f}" y="{py(-2.85):.0f}" fill="{RED}">sum</text>')
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(k):.1f}" y="{Y0 + 21}">10{str(k).translate(sup)}</text>' for k in range(-1, 6)]
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 45}">frequency / lowest critical frequency</text>')
out.append(f'<text transform="translate(318 {(Y0 + Y1) / 2:.0f}) rotate(-90)">emitted power per Hz (relative)</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{X0 - 8}" y="{py(k) + 5:.1f}">10{str(k).translate(sup)}</text>' for k in range(-4, 2)]
out.append(f'</g><text x="{X0}" y="16">many electrons: a power law</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
