"""Antennas: current and pattern of a half-wave dipole, and patterns of two-antenna arrays.

Left: power patterns cos^2(pi/2 cos t)/sin^2 t (half-wave) and sin^2 t (short dipole), wire vertical, and
the current cos(kz) along the wire. Right: power patterns cos^2((kd cos p - delta)/2) in the plane
perpendicular to the wires, for d = lambda/2 in phase and d = lambda/4 with delta = 90 degrees.
Used by content/electromagnetism/radiation/antennas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/half-wave-dipole-and-pairs.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def polar(cx, cy, size, power, color, extra="", fill="none"):
    """Closed polar curve of power(angle); the angle is measured from the horizontal, anticlockwise."""
    pts = []
    for i in range(120):
        a = 2 * pi * (i + 0.5) / 120               # never exactly along the wire, where 0/0 occurs
        r = size * power(a)
        pts.append(f"{cx + r * cos(a):.1f} {cy - r * sin(a):.1f}")
    out.append(f'<path d="M{"L".join(pts)}z" fill="{fill}" fill-opacity=".12" stroke="{color}" '
               f'stroke-width="2.4" {extra}/>')


DASH = 'stroke-dasharray="7 4"'
# --- Left: the wire is vertical, so theta = 90 degrees - a and cos(theta) = sin(a) ---
CX, CY, S, L = 170, 180, 135, 95                   # L: half the length of the wire, pixels
polar(CX, CY, S, lambda a: (cos(pi / 2 * sin(a)) / cos(a)) ** 2, BLUE, fill=BLUE)
polar(CX, CY, S, lambda a: cos(a) ** 2, RED, DASH)
cur = "L".join(f"{CX + 34 * cos(pi / 2 * i / 12):.1f} {CY - L * i / 12:.1f}" for i in range(-12, 13))
line("M" + cur, GREEN, 2.4, 'stroke-dasharray="2 4"')
line(f"M{CX} {CY - L}V{CY - 4}M{CX} {CY + 4}V{CY + L}", INK, 5)
text(CX + 24, CY - 76, "current", "start", GREEN)
text(CX - 12, CY - L + 8, "λ/2", "end")
text(CX + 78, CY - 5, "half-wave", color=BLUE)
text(CX - 75, CY + 80, "short dipole", color=RED)
text(CX, 20, "one antenna, in a plane containing it")

# --- Right: pairs, seen along the wires; the line from first to second points right ---
PX, PY, Q = 525, 180, 120
polar(PX, PY, Q, lambda a: cos(pi / 2 * cos(a)) ** 2, BLUE, fill=BLUE)
polar(PX, PY, Q, lambda a: cos(pi / 4 * (cos(a) - 1)) ** 2, RED, DASH)
for dx, col in ((26, BLUE), (13, RED)):
    out.append(f'<circle cx="{PX - dx}" cy="{PY}" r="4.5" fill="{col}"/><circle cx="{PX + dx}" cy="{PY}" r="4.5" fill="{col}"/>')
text(PX - 34, 78, "λ/2, in phase", "end", BLUE)
text(PX + 92, PY + 92, "λ/4, right", "start", RED)
text(PX + 92, PY + 109, "one late", "start", RED)
text(PX, 20, "two antennas, seen end-on")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
