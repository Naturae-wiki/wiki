"""Conditions on fields at the surface between two media.

Left: the flat box (normal components) and the narrow loop (tangential components) across a surface.
Middle: E crossing from air into glass (relative permittivity 4.7) at 45 degrees, to scale.
Right: B leaving a linear material of relative permeability 5 at 65 degrees from the normal, to scale.
Used by content/electromagnetism/fields-in-matter/boundary-conditions-at-interfaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/interface-box-loop-and-bending.py
"""
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 330
YS = 170                                      # pixel row of the surface
EPS, MU = 4.7, 5.0

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def seg(x1, y1, x2, y2, color=INK, w=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, w=2.2, dash=""):
    a, s = atan2(y2 - y1, x2 - x1), 9
    seg(x1, y1, x2 - 0.8 * s * cos(a), y2 - 0.8 * s * sin(a), color, w, dash)
    p = [(x2, y2)] + [(x2 - s * cos(a + k), y2 - s * sin(a + k)) for k in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


def it(s, sub=""):
    low = f'<tspan font-size="10" dy="4">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def medium(x0, x1, top, bottom):
    """The lower half is shaded; the surface is the thick line."""
    out.append(f'<rect x="{x0}" y="{YS}" width="{x1 - x0}" height="125" fill="{INK}" fill-opacity=".09"/>')
    seg(x0, YS, x1, YS, INK, 2)
    text((x0 + x1) / 2, 40, top)
    text(x0 + 60 if "tspan" in bottom else (x0 + x1) / 2, 314, bottom,
         "start" if "tspan" in bottom else "middle")


def bending(xc, v1, v2, color, name):
    """Field v = (tangential, downward normal) above and below the surface, both to scale."""
    seg(xc, 55, xc, 290, INK, 1, "2 4")
    for (t, n), up in ((v1, True), (v2, False)):
        xa, ya = (xc - t, YS - n) if up else (xc, YS)
        arrow(xa, ya, xa + t, ya + n, color, 2.8)
        corner = (xa, ya + n) if up else (xa + t, ya)
        if up:                                # tangential part along the surface, normal part beside it
            seg(xa, ya, xa, ya + n - 2, color, 1.8, "2 3")
            seg(xa, YS - 4, xc - 4, YS - 4, color, 1.8, "7 4")
        else:
            seg(xc, YS + 5, xa + t, YS + 5, color, 1.8, "7 4")
            seg(corner[0], YS + 2, corner[0], ya + n, color, 1.8, "2 3")
        ang = degrees(atan2(t, n))
        if up:
            text(xc + 8, 100, f'{it(name, "1")}<tspan dy="-4">: {ang:.0f}° from</tspan>', "start")
            text(xc + 8, 118, "the normal", "start")
        else:
            text(xc + 8, 240, f'{it(name, "2")}<tspan dy="-4">: {ang:.0f}°</tspan>', "start")


# --- Left: box and loop ---
medium(20, 250, "medium 2", "medium 1")
out.append(f'<g fill="none" stroke="{BLUE}" stroke-width="2"><ellipse cx="78" cy="{YS - 20}" rx="38" ry="10"/>'
           f'<path d="M40 {YS - 20}V{YS + 20}A38 10 0 0 0 116 {YS + 20}V{YS - 20}"/></g>')
arrow(78, YS - 20, 78, YS - 78, BLUE)
arrow(78, YS + 30, 78, YS + 84, BLUE)
text(90, YS - 62, "+" + it("n"), "start")
text(90, YS + 76, "−" + it("n"), "start")
out.append(f'<rect x="148" y="{YS - 20}" width="84" height="40" fill="none" stroke="{RED}" '
           'stroke-width="2" stroke-dasharray="7 3"/>')
arrow(205, YS - 20, 180, YS - 20, RED)
arrow(175, YS + 20, 202, YS + 20, RED)
text(190, YS - 32, it("ℓ"))
text(143, YS + 40, it("h"), "end")
seg(143, YS + 28, 147, YS + 16, INK, 1)
text(190, YS + 60, "loop")
text(78, YS + 106, "box")

# --- Middle: E from air into glass ---
medium(270, 480, "air", f"glass, {it('ε', 'r')}<tspan dy='-4'> = {EPS}</tspan>")
S = 85.0
bending(362, (S, S), (S, S / EPS), BLUE, "E")

# --- Right: B out of a magnetic material (below) into air: drawn upwards ---
medium(500, 710, "air", f"{it('μ', 'r')}<tspan dy='-4'> = {MU:.0f}</tspan>")
a, B = radians(65), 105.0
t1, n1 = B * sin(a), B * cos(a)
t2, n2 = t1 / MU, n1
xc = 612
seg(xc, 55, xc, 290, INK, 1, "2 4")
arrow(xc - t1, YS + n1, xc, YS, RED, 2.8)
seg(xc - t1, YS + n1 - 3, xc - t1, YS + 2, RED, 1.8, "2 3")
seg(xc - t1, YS + 5, xc - 6, YS + 5, RED, 1.8, "7 4")
arrow(xc, YS, xc + t2, YS - n2, RED, 2.8)
seg(xc + t2, YS - 2, xc + t2, YS - n2 + 10, RED, 1.8, "2 3")
seg(xc, YS - 5, xc + t2, YS - 5, RED, 1.8, "7 4")
text(xc + 28, YS - 50, f'{it("B", "2")}<tspan dy="-4">: {degrees(atan2(t2, n2)):.0f}°</tspan>', "start")
text(xc + 8, YS + 50, f'{it("B", "1")}<tspan dy="-4">: {degrees(a):.0f}°</tspan>', "start")
assert abs(hypot(t1, n1) - B) < 1e-9

text(135, 18, "how to derive them")
text(375, 18, "electric field")
text(605, 18, "magnetic field")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
