"""Coefficient of performance of a heat pump against outdoor temperature.

Solid and dashed thick lines: the reversible limit T_h/(T_h - T_c) for delivery at 35 C and 55 C.
Thin lines: 45 % of the limit, an illustrative figure for a good real machine.
Used by content/thermodynamics/second-law/refrigerators-and-heat-pumps.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/heat-pump-performance.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


K, SHARE = 273.15, 0.45
Y0, Y1 = 250, 25


def limit(tc, th):
    """Reversible heat pump from tc to th, both in Celsius."""
    return (th + K) / (th - tc)


def at(tc, k):
    return 60 + (tc + 20) / 35 * 420, Y0 - k / 16 * (Y0 - Y1)


path(f"M60 {Y1 - 6}V{Y0}H484")
for t in range(-20, 16, 5):
    x = at(t, 0)[0]
    path(f"M{x:.1f} {Y0}v4")
    text(x, Y0 + 18, str(t).replace("-", "−"))
for k in range(0, 17, 4):
    y = at(-20, k)[1]
    path(f"M60 {y:.1f}h-4")
    text(52, y + 4, str(k), INK, "end")
ends = {}
for th, color, dash in ((35, RED, ""), (55, BLUE, "7 4")):
    for share, width in ((1, 2.6), (SHARE, 1.3)):
        curve([at(t / 2, share * limit(t / 2, th)) for t in range(-40, 31, 5)], color, width, dash)
        x, y = at(15, share * limit(15, th))
        name = "limit" if share == 1 else "45 % of limit"
        text(x + 8, y + 4, f"{th} °C, {name}", color, "start")
path(f"M60 {at(0, 1)[1]:.1f}H480", INK, 1.3, "2 3")
text(488, at(0, 1)[1] + 4, "electric heater: 1", INK, "start")
for th, color in ((35, RED), (55, BLUE)):
    x, y = at(0, limit(0, th))
    dot(x, y, color)
    text(x - 6, y - 10, f"{limit(0, th):.1f}", color)
text(270, Y0 + 40, "outdoor temperature (°C)")
text(0, 0, "heat delivered / work", extra=f' transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
