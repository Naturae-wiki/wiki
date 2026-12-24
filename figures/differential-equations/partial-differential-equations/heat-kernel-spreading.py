"""Spreading of a heat pulse in copper.

Left: temperature rise after 1 MJ/m^2 is released on a plane in copper, at 25, 100 and 400 s.
Right: standard deviation of the profile against time, sigma = sqrt(2 D t).

Used by content/differential-equations/partial-differential-equations/heat-equation.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/heat-kernel-spreading.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    """Text rotated to read upwards, for the vertical axis."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


D, RHO_C, Q = 401 / (8960 * 385), 8960 * 385, 1e6
sigma = lambda t: sqrt(2 * D * t)
rise = lambda x, t: Q / RHO_C / (sigma(t) * sqrt(2 * pi)) * exp(-x * x / (2 * sigma(t) ** 2))
CASES = ((25, RED, ""), (100, BLUE, "8 4"), (400, GREEN, "2 4"))
px = lambda x: 192 + 200 * x         # x in m
py = lambda v: 252 - 130 * v
path(f"M{px(-0.7):.1f} 40V252H{px(0.7):.1f}")
path("".join(f"M{px(x / 10):.1f} 252v4" for x in (-6, -3, 0, 3, 6))
     + "".join(f"M{px(-0.7):.1f} {py(v / 2):.1f}h-4" for v in range(4)))
for x in (-6, -3, 0, 3, 6):
    text(px(x / 10), 269, f"{x / 10:g}".replace("-", "−"))
for v in range(4):
    text(px(-0.7) - 7, py(v / 2) + 4, f"{v / 2:g}", "end")
for t, color, dash in CASES:
    n = 3.6 * sigma(t) if t < 400 else 0.7
    line([(px(n * i / 22), py(rise(n * i / 22, t))) for i in range(-22, 23)], color, 2.2, dash)
text(px(0.1), py(1.25), "25 s", "start", RED)
text(px(0.17), py(0.56), "100 s", "start", BLUE)
text(px(0.42), py(0.22), "400 s", "start", GREEN)
text(px(0), 288, f"position x (m)")
vtext(14, 148, "temperature rise (K)")
text(px(0), 22, "same area, lower and wider")

qx = lambda t: 420 + 0.52 * t
qy = lambda s: 252 - 620 * s
path(f"M{qx(0):.1f} 40V252H{qx(430):.1f}")
path("".join(f"M{qx(t):.1f} 252v4" for t in range(0, 401, 100))
     + "".join(f"M{qx(0):.1f} {qy(s / 10):.1f}h-4" for s in range(4)))
for t in range(0, 401, 100):
    text(qx(t), 269, t)
for s in range(4):
    text(qx(0) - 7, qy(s / 10) + 4, f"{s / 10:g}", "end")
line([(qx(430 * (i / 24) ** 2), qy(sigma(430 * (i / 24) ** 2))) for i in range(25)], INK, 2)
for t, color, dash in CASES:
    x, y = qx(t), qy(sigma(t))
    path(f"M{qx(0):.1f} {y:.1f}H{x:.1f}V252", color, 1.2, dash or "")
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')
    if t < 400:
        text(qx(100) + 8, y + (4 if t < 100 else 15), f"{sigma(t):.3f} m", "start", color)
    else:
        text(x, y - 11, f"{sigma(t):.3f} m", "end", color)
text(qx(215), 288, f"time t (s)")
vtext(384, 148, f"width σ (m)")
text(qx(215), 22, "four times the time, twice the width")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
