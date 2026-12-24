"""Tilted dumbbell: angular momentum not parallel to angular velocity.

Masses of 1 kg at (1, 0, 1) m and (-1, 0, -1) m, omega = (0, 0, 1) rad/s. The script computes
L = sum of m r x (omega x r) = (-2, 0, 2) kg m^2/s, and the same after half a turn.
Used by content/mechanics/rigid-body/inertia-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/dumbbell-angular-momentum.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(s, sub=""):
    """Italic symbol with an optional subscript."""
    tail = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, w=1.5, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{extra}/>')


def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, w, dash)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')



def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


OMEGA = (0, 0, 1)
S, SL = 62, 44  # pixels per metre, pixels per kg m^2/s
for cx, side, label in ((165, 1, "at one instant"), (495, -1, "half a turn later")):
    cy = 158
    masses = [(side, 0, 1), (-side, 0, -1)]
    L = [sum(c) for c in zip(*(cross(r, cross(OMEGA, r)) for r in masses))]
    torque = cross(OMEGA, L)
    path(f"M{cx} {cy + 105}V{cy - 136}", INK, 1, "8 3 2 3")
    # circle swept by the tip of L
    out.append(f'<ellipse cx="{cx}" cy="{cy - SL * L[2]:.1f}" rx="{SL * abs(L[0])}" ry="13" fill="none" '
               f'stroke="{RED}" stroke-dasharray="3 3"/>')
    (xa, _, za), (xb, _, zb) = masses
    path(f"M{cx + S * xa} {cy - S * za}L{cx + S * xb} {cy - S * zb}", INK, 3)
    for x, _, zz in masses:
        out.append(f'<circle cx="{cx + S * x}" cy="{cy - S * zz}" r="10" fill="{OCHRE}" stroke="{INK}"/>')
    arrow(cx, cy, cx, cy - 78, BLUE, 3)
    text(cx + 8 * -side, cy - 60, it("ω"), "end" if side > 0 else "start", BLUE, ' font-size="14"')
    tip = (cx + SL * L[0], cy - SL * L[2])
    arrow(cx, cy, *tip, RED, 3)
    text(tip[0] - side * 12, tip[1] + 14, it("L"), "end" if side > 0 else "start", RED, ' font-size="14"')
    # torque: along -y (towards the reader) or +y (away from the reader)
    tx, ty = cx + side * 60, cy + 22
    out.append(f'<circle cx="{tx}" cy="{ty}" r="8" fill="#fff" stroke="{GREEN}" stroke-width="2"/>')
    if torque[1] < 0:
        out.append(f'<circle cx="{tx}" cy="{ty}" r="2.6" fill="{GREEN}"/>')
        note = "towards you"
    else:
        path(f"M{tx - 5} {ty - 5}l10 10m0 -10l-10 10", GREEN, 2)
        note = "away from you"
    text(tx + side * 14, ty + 4, "torque", "start" if side > 0 else "end", GREEN)
    text(tx + side * 14, ty + 19, note, "start" if side > 0 else "end", GREEN)
    text(cx, 290, label, "middle")
arrow(26, 270, 62, 270, INK, 1.2)
arrow(26, 270, 26, 234, INK, 1.2)
text(66, 274, it("x"))
text(26, 229, it("z"), "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
