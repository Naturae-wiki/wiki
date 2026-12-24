"""Fabry-Perot interferometer: the transmitted beams, and the transmission they add up to.

Left: a ray between two parallel mirrors leaves a series of parallel transmitted rays, each with
two more reflections than the one before; the drawing is to scale for its angle of 15 degrees.
Right: T = 1 / (1 + F sin^2(delta / 2)) against delta / (2 pi), for lossless mirrors of
reflectance 0.04, 0.5 and 0.9.
Used by content/optics/wave-optics/fabry-perot-interferometer.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/fabry-perot-beams-and-transmission.py
"""
from math import pi, radians, sin, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def ray(x1, y1, x2, y2, color, width=2.0, at=0.6):
    """Line from 1 to 2 with an arrowhead at the fraction `at` of its length."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    tx, ty = x1 + at * dx, y1 + at * dy
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{width:.1f}"/><polygon fill="{color}" points="{tx:.1f},{ty:.1f} '
            f'{tx - 8 * ux + 3.5 * uy:.1f},{ty - 8 * uy - 3.5 * ux:.1f} '
            f'{tx - 8 * ux - 3.5 * uy:.1f},{ty - 8 * uy + 3.5 * ux:.1f}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: beams between two vertical mirrors ---
XA, XB, YA, TH = 80, 180, 50, radians(15)
h = (XB - XA) * tan(TH)                       # rise per crossing
out.append(f'<path d="M{XA - 3} 24V262M{XB + 3} 24V262" stroke="{INK}" stroke-width="6"/>')
out.append(ray(10, YA - 70 * tan(TH), XA, YA, INK))
for i in range(6):                            # crossings, thinner as the light weakens
    y1, y2 = YA + i * h, YA + (i + 1) * h
    a, b = (XA, XB) if i % 2 == 0 else (XB, XA)
    out.append(ray(a, y1, b, y2, BLUE, 2.2 - 0.25 * i))
    if i % 2 == 0:
        out.append(ray(XB, y2, XB + 62, y2 + 62 * tan(TH), RED, 2.2 - 0.25 * i, 0.98))
        out.append(text(XB + 68, y2 + 62 * tan(TH) + 5, i // 2 + 1, "start", RED))
yb = YA + h
out.append(f'<path d="M{XB} {yb:.1f}h-78" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(text(XB - 68, yb - 4, it("θ")))
out.append(f'<path d="M{XA} 278H{XB}m-7 -4l7 4l-7 4M{XA + 7} 274l-7 4l7 4" stroke="{INK}" '
           f'fill="none"/>')
out.append(text((XA + XB) / 2 - 4, 297, it("d")))
out.append(text((XA + XB) / 2 - 4, 246, it("n")))
out.append(text(XB + 34, 270, "transmitted", "start", RED))

# --- Right: transmission ---
X0, X1, Y0, Y1 = 366, 640, 262, 34


def px(v):
    return X0 + (v + 0.25) / 2.5 * (X1 - X0)


def py(t):
    return Y0 - t * (Y0 - Y1)


def trans(r, v):
    f = 4 * r / (1 - r) ** 2
    return 1 / (1 + f * sin(pi * v) ** 2)


ticks = "".join(f"M{px(v):.1f} {Y0}v4" for v in (0, 1, 2))
ticks += "".join(f"M{X0} {py(v / 4):.1f}h-4" for v in range(5))
out.append(f'<path d="M{X0} {Y1 - 6}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
for r, color, dash in [(0.04, INK, "2 4"), (0.5, BLUE, "7 4"), (0.9, RED, "")]:
    n = 250
    pts = " ".join(f"{px(v):.1f},{py(trans(r, v)):.1f}"
                   for v in (-0.25 + 2.5 * i / n for i in range(n + 1)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" fill="none"{d}/>')
out.append(text(px(0.5) - 29, py(trans(0.04, 0.5)) + 18, it("R") + " = 0.04"))
out.append(text(px(0.5) - 25, py(0.28), it("R") + " = 0.5", "start", BLUE))
out.append(text(px(0.5) - 25, py(trans(0.9, 0.5)) - 7, it("R") + " = 0.9", "start", RED))
for v in (0, 1, 2):
    s = "m" if v == 0 else f"m + {v}"
    out.append(text(px(v), Y0 + 19, s, "middle"))
for v in (0, 0.5, 1):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v:g}", "end"))
out.append(text((X0 + X1) / 2, Y0 + 42, "path difference in wavelengths", "middle"))
out.append(f'<text transform="translate(324 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           f'transmitted / incident</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
