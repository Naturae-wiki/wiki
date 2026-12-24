"""The Bloch sphere and the effect of a Hadamard gate.

Left: sphere in an oblique projection with the state theta = 60 deg, phi = 90 deg. Right: probability
of the result +1 along x, y and z before and after the gate, p = (1 + r_i) / 2.
Used by content/quantum-mechanics/quantum-information-and-computation/qubit.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/qubit-bloch-sphere.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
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


THETA, PHI = pi / 3, pi / 2
STATE = (sin(THETA) * cos(PHI), sin(THETA) * sin(PHI), cos(THETA))
AFTER = (STATE[2], -STATE[1], STATE[0])  # Hadamard: exchange x and z, reverse y

# --- Left: sphere, orthographic view from azimuth 30 deg and elevation 20 deg ---
CX, CY, R = 165, 160, 115
AZ, EL = pi / 6, pi / 9


def proj(x, y, z):
    """Pixel position of a point of the unit ball."""
    right = -x * sin(AZ) + y * cos(AZ)
    up = -(x * cos(AZ) + y * sin(AZ)) * sin(EL) + z * cos(EL)
    return CX + R * right, CY - R * up


out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
front = [AZ - pi / 2 + i * pi / 30 for i in range(31)]
curve([proj(cos(a), sin(a), 0) for a in front], INK, "", 0.9)
curve([proj(cos(a + pi), sin(a + pi), 0) for a in front], INK, "3 3", 0.9)
for axis, name, dx, dy in (((1, 0, 0), "x", -8, 14), ((0, 1, 0), "y", 12, 6), ((0, 0, 1), "z", 0, -7)):
    path("M{:.1f} {:.1f}L{:.1f} {:.1f}".format(*proj(0, 0, 0), *proj(*axis)), INK, 0.8, "3 3")
    end = proj(*(1.28 * a for a in axis))
    arrow(*proj(*axis), *end, INK, 1)
    text(end[0] + dx, end[1] + dy, name, extra=' font-style="italic"')
tip, foot = proj(*STATE), proj(STATE[0], STATE[1], 0)
path("M{:.1f} {:.1f}L{:.1f} {:.1f}".format(*tip, *foot), BLUE, 1, "3 3")
arrow(*proj(0, 0, 0), *tip, RED, 2.6)
curve([proj(0, 0.35 * sin(i * THETA / 12), 0.35 * cos(i * THETA / 12)) for i in range(13)], RED, "", 1.3)
curve([proj(0.4 * cos(i * PHI / 12), 0.4 * sin(i * PHI / 12), 0) for i in range(13)], BLUE, "", 1.3)
q = proj(0, 0.21 * sin(THETA / 2), 0.21 * cos(THETA / 2))
text(q[0], q[1] + 3, "θ", color=RED)
q = proj(0.55 * cos(PHI / 2), 0.55 * sin(PHI / 2), 0)
text(q[0], q[1] + 6, "φ", color=BLUE)
text(tip[0] - 2, tip[1] - 9, "state", "middle", RED)
for z, label, dx, dy in ((1, "|0&gt;", -19, 16), (-1, "|1&gt;", 0, 19)):
    p = proj(0, 0, z)
    dot(*p, INK, 4)
    text(p[0] + dx, p[1] + dy, label)

# --- Right: bars ---
X0, X1, Y0, Y1 = 405, 660, 252, 50


def py(p):
    return Y0 - (Y0 - Y1) * p


out.append(f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" '
           f'patternTransform="rotate(45)"><path d="M0 0V6" stroke="{RED}" stroke-width="3"/></pattern></defs>')
path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{X0} {py(i / 4):.1f}h-4" for i in range(5)))
path(f"M{X0} {py(0.5):.1f}H{X1}", INK, 0.6, "3 3")
for i in range(5):
    text(X0 - 8, py(i / 4) + 4, f"{i / 4:g}", "end")
for k, name in enumerate("xyz"):
    c = X0 + 45 + 82 * k
    for x, r, fill, color in ((c - 30, STATE[k], BLUE, BLUE), (c + 2, AFTER[k], "url(#h)", RED)):
        p = (1 + r) / 2
        out.append(f'<rect x="{x}" y="{py(p):.1f}" width="28" height="{Y0 - py(p):.1f}" fill="{fill}" stroke="{color}"/>')
        text(x + 14, py(p) - 5, f"{p:.2f}", color=color)
    text(c, Y0 + 17, name, extra=' font-style="italic"')
text((X0 + X1) / 2, Y0 + 38, "axis of the measurement")
vtext(X0 - 44, (Y0 + Y1) / 2, "probability of the result +1")
out.append(f'<rect x="{X0 + 5}" y="12" width="14" height="12" fill="{BLUE}"/>')
text(X0 + 25, 22, "before the gate", "start", BLUE)
out.append(f'<rect x="{X0 + 137}" y="12" width="14" height="12" fill="url(#h)" stroke="{RED}"/>')
text(X0 + 157, 22, "after the gate", "start", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
