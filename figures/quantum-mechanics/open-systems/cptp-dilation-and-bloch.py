"""Two views of a completely positive trace-preserving (CPTP) map.

Left: a joint unitary on system and environment, then the partial trace over the environment.
Right: x-z section of the Bloch ball and its image under amplitude damping (gamma = 0.36) and
dephasing (p = 0.2).
Used by content/quantum-mechanics/open-systems/cptp-maps.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/cptp-dilation-and-bloch.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 322
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
    path(f"M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z", color, 1, "", color)


GAMMA, P = 0.36, 0.2

# --- Left: circuit ---
arrow(70, 100, 152, 100, BLUE)
arrow(70, 200, 152, 200, RED, 2, "7 4")
out.append(f'<rect x="152" y="72" width="70" height="156" fill="none" stroke="{INK}" stroke-width="1.6"/>')
text(187, 155, "U", extra=' font-size="18" font-style="italic"')
arrow(222, 100, 306, 100, BLUE)
arrow(222, 200, 290, 200, RED, 2, "7 4")
path("M292 184V216M298 190V210M304 196V204", RED, 2)
text(62, 104, "ρ", "end", BLUE, ' font-size="15"')
text(62, 204, "|e₀&gt;", "end", RED)
text(314, 104, "ℰ(ρ)", "start", BLUE, ' font-size="15"')
text(110, 88, "system", color=BLUE)
text(104, 220, "environment", color=RED)
text(290, 236, "traced out", color=RED)
text(187, 60, "joint evolution")

# --- Right: Bloch section ---
CX, CY, R = 530, 158, 112


def disc(x, z):
    return CX + R * x, CY - R * z


def damp(x, z):
    """Amplitude damping on a Bloch vector in the x-z plane."""
    return sqrt(1 - GAMMA) * x, GAMMA + (1 - GAMMA) * z


def dephase(x, z):
    return (1 - 2 * P) * x, z


circle = [(sin(i * pi / 36), cos(i * pi / 36)) for i in range(73)]
path(f"M{CX - R - 12} {CY}H{CX + R + 12}M{CX} {CY + R + 12}V{CY - R - 12}", INK, 0.6)
text(CX + R + 20, CY + 4, "x")
text(CX - 10, CY - R - 8, "z")
curve([disc(*q) for q in circle], INK, "", 1)
curve([disc(*dephase(*q)) for q in circle], BLUE, "7 4")
curve([disc(*damp(*q)) for q in circle], RED)
a, b = disc(1, 0), disc(*damp(1, 0))
arrow(a[0], a[1], b[0] + 5, b[1] + 7, INK, 1)
dot(*a, INK, 4, "white")
dot(*b, RED, 4)
dot(*disc(*damp(0, 0)), RED, 3)
text(a[0] + 15, a[1] - 9, "|+&gt;")
text(CX + 18, CY - R - 6, "|0&gt;")
text(CX + 18, CY + R + 15, "|1&gt;")
path("M398 308h24", RED, 2)
text(427, 312, "amplitude damping", "start", RED)
path("M564 308h24", BLUE, 2, "7 4")
text(593, 312, "dephasing", "start", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
