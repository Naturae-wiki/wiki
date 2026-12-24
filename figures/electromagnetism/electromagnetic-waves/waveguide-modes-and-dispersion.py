"""Field profiles, bouncing waves and dispersion curves of a rectangular waveguide (WR-90).

Left, top: |E| pattern sin(m pi x / a) across the wide side for TE10 and TE20. Left, bottom: the zigzag
path of the plane waves that make up TE10 at 10 GHz, seen from above, to scale.
Right: f = sqrt(fc^2 + (c kz / 2 pi)^2) for TE10, TE20, TE01 and TE11/TM11, with the light line.
Used by content/electromagnetism/electromagnetic-waves/waveguides.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/waveguide-modes-and-dispersion.py
"""
from math import acos, atan2, cos, degrees, hypot, pi, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 370
C, A, B = 299792458.0, 22.86e-3, 10.16e-3
F = 10e9                                      # frequency of the zigzag drawing

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def arrow(x1, y1, x2, y2, color=INK, w=2.2, s=9):
    a = atan2(y2 - y1, x2 - x1)
    p = [(x2, y2)] + [(x2 - s * cos(a + k), y2 - s * sin(a + k)) for k in (0.42, -0.42)]
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2 - s * .8 * cos(a):.1f} {y2 - s * .8 * sin(a):.1f}" '
               f'stroke="{color}" stroke-width="{w}"/><polygon points="'
               + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


def cutoff(m, n):
    return C / 2 * hypot(m / A, n / B)


# --- Left, top: profiles across the wide side ---
XL, XR, YM, AMP = 50, 290, 100, 48
out.append(f'<path d="M{XL} {YM}H{XR}" stroke="{INK}"/>'
           f'<path d="M{XL} 42V158M{XR} 42V158" stroke="{INK}" stroke-width="5"/>')
for m, color, dash in ((1, RED, ""), (2, BLUE, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{XL + (XR - XL) * i / 40:.1f},{YM - AMP * sin(m * pi * i / 40):.1f}" for i in range(41))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{dash}/>')
text(196, 45, "TE10", "start", RED)
text(188, 142, "TE20", "end", BLUE)
text(170, 18, "electric field across the guide")
text(XL, 178, "x = 0")
text(XR, 178, "x = a")

# --- Left, bottom: zigzag seen from above ---
YA, YB2 = 218, 308                            # the two side walls
theta = acos(sqrt(1 - (cutoff(1, 0) / F) ** 2))
step = (YB2 - YA) / tan(theta)
out.append(f'<path d="M20 {YA}H320M20 {YB2}H320" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M20 {(YA + YB2) / 2}H320" stroke="{INK}" stroke-dasharray="2 4"/>')
x, y, y2 = 20.0, YB2 - 2.5, YA + 2.5
s = (y - y2) / tan(theta)
for _ in range(3):
    arrow(x, y, x + s, y2, GREEN)
    x, y, y2 = x + s, y2, y
xm, ym = 20 + s / 2, (YA + YB2) / 2           # where the first leg crosses the axis
out.append(f'<path d="M{xm + 26:.1f} {ym}A26 26 0 0 0 {xm + 26 * cos(theta):.1f} {ym - 26 * sin(theta):.1f}" '
           f'fill="none" stroke="{INK}"/>')
text(xm + 30, ym + 17, f"{degrees(theta):.0f}°", "start")
text(170, 335, "path of the two plane waves at 10 GHz")
text(170, 353, "(from above, along the guide)")

# --- Right: dispersion ---
X0, X1, Y0, Y1, KMAX, FMAX = 390, 640, 310, 35, 400.0, 22.0


def px(k):
    return X0 + k / KMAX * (X1 - X0)


def py(f):
    return Y0 - f / FMAX * (Y0 - Y1)


f10, f20 = cutoff(1, 0) / 1e9, cutoff(2, 0) / 1e9
out.append(f'<rect x="{X0}" y="{py(f20):.1f}" width="{X1 - X0}" height="{py(f10) - py(f20):.1f}" '
           f'fill="{RED}" fill-opacity=".10"/>')
ticks = "".join(f"M{px(k):.1f} {Y0}v5" for k in range(0, 401, 100))
ticks += "".join(f"M{X0} {py(f):.1f}h-5" for f in range(0, 21, 5))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {Y0}L{X1} {py(C * KMAX / 2 / pi / 1e9):.1f}" stroke="{INK}" stroke-width="1.8" '
           'stroke-dasharray="2 4"/>')
for (m, n), color, dash, label in (((1, 0), RED, "", "TE10"), ((2, 0), BLUE, "7 4", "TE20"),
                                   ((0, 1), GREEN, "10 3 2 3", "TE01"), ((1, 1), INK, "4 3", "TE11, TM11")):
    pts, end = [], 0
    for i in range(31):
        k = KMAX * i / 30
        f = hypot(cutoff(m, n), C * k / 2 / pi) / 1e9
        if f <= FMAX + 1.5:
            pts.append(f"{px(k):.1f},{py(f):.1f}")
            end = k, f
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.2"{d}/>')
    if label == "TE10":
        text(X1 + 6, py(end[1]) - 1, label, "start", color)
for lab, fy, col in (("TE20", 13.55, BLUE), ("TE01", 15.2, GREEN), ("TE11, TM11", 17.7, INK)):
    text(px(6), py(fy), lab, "start", col)
text(px(395), py(8), "only TE10 travels", "end")
for k in range(0, 401, 100):
    text(px(k), Y0 + 20, f"{k}")
for f in range(0, 21, 5):
    text(X0 - 9, py(f) + 4, f"{f}", "end")
text((X0 + X1) / 2, Y0 + 42, "wavenumber along the guide (rad/m)")
text(X0 - 25, 18, "frequency (GHz)", "start")
text(X1 + 6, py(C * KMAX / 2 / pi / 1e9) + 14, "light", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
