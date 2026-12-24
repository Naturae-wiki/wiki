"""Synchrotron radiation: the forward beam in the plane of the orbit, and the pulse an observer receives.

Left: dP/dOmega in the orbital plane, (cos t - beta)^2 / (1 - beta cos t)^5, for beta = 0 and 0.9, each
scaled to its own size. Right: E = (1 - u^2)/(1 + u^2)^3 against omega_c t = (3/4)(u + u^3/3).
Used by content/electromagnetism/radiation/synchrotron-radiation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/synchrotron-beam-and-pulse.py
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def head(x, y, dx, dy, color=INK):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    out.append(f'<polygon points="{x},{y} {x - 11 * dx - 5 * dy},{y - 11 * dy + 5 * dx} '
               f'{x - 11 * dx + 5 * dy},{y - 11 * dy - 5 * dx}" fill="{color}"/>')


# --- Left: polar pattern in the plane of the orbit ---
CX, CY = 110, 200


def pattern(beta, size):
    """Polar curve with maximum radius `size` (the maximum is straight ahead)."""
    top = (1 - beta) ** -3
    pts = []
    for i in range(181):
        t = radians(180 * (i / 90 - 1) * abs(i / 90 - 1))     # denser near the forward direction
        r = size * (cos(t) - beta) ** 2 / (1 - beta * cos(t)) ** 5 / top
        pts.append(f"{CX + r * cos(t):.1f} {CY - r * sin(t):.1f}")
    return "M" + "L".join(pts) + "z"


out.append(f'<path d="{pattern(0.9, 225)}" fill="{RED}" fill-opacity=".16" stroke="{RED}" stroke-width="2.4"/>')
line(pattern(0, 72), BLUE, 2.2, 'stroke-dasharray="6 4"')
line(f"M{CX} {CY}V108", w=2.2)
head(CX, 100, 0, -1)
line(f"M{CX} {CY}H352", w=1.6)
head(362, CY, 1, 0)
out.append(f'<circle cx="{CX}" cy="{CY}" r="5" fill="{INK}"/>')
text(CX, 90, "acceleration a")
text(350, CY + 22, "velocity v")
text(255, CY - 36, "0.9 c", color=RED)
text(70, CY + 58, "slow charge", color=BLUE)
text(185, 20, "power in the plane of the orbit")
text(185, 38, "(length of the radius at each angle)")

# --- Right: pulse ---
X0, X1, YZ, YT, TM = 420, 680, 225, 70, 5.0


def px(t):
    return (X0 + X1) / 2 + t / TM * (X1 - X0) / 2


def py(e):
    return YZ - e * (YZ - YT)


line(f"M{X0} {YZ}H{X1}M{px(0):.0f} {YT - 14}V{YZ + 24}", w=1.2)
line("".join(f"M{px(t):.1f} {YZ - 3}v6" for t in range(-4, 5)), w=1.2)
us = [i / 24 for i in range(-57, 58)]
pts = [(0.75 * (u + u**3 / 3), (1 - u * u) / (1 + u * u) ** 3) for u in us]
line("M" + "L".join(f"{px(t):.1f} {py(e):.1f}" for t, e in pts if abs(t) <= TM), RED, 2.6)
for t in (-1, 1):
    line(f"M{px(t):.1f} {YZ}V{YZ + 42}", w=1.2, extra='stroke-dasharray="3 3"')
line(f"M{px(-1) + 9:.1f} {YZ + 38}H{px(1) - 9:.1f}", w=1.6)
head(round(px(1), 1), YZ + 38, 1, 0)
head(round(px(-1), 1), YZ + 38, -1, 0)
text(px(0), YZ + 58, "2 units")
for t in (-4, -2, 2, 4):
    text(px(t), YZ + 20, str(t).replace("-", "−"))
text(550, 20, "electric field received")
text(550, YZ + 85, "time × critical angular frequency")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
