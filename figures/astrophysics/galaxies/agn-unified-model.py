"""Active galactic nucleus: the parts seen from the side, and the apparent speed of its jet.

Left: schematic cross-section (not to scale) with black hole, disk, broad-line clouds, dusty torus,
narrow-line clouds and jets, and three directions of view. Right: apparent transverse speed
beta sin(theta) / (1 - beta cos(theta)) of a jet blob against the angle to the line of sight.
Used by content/astrophysics/galaxies/active-galactic-nuclei.md.
Run: python figures/astrophysics/galaxies/agn-unified-model.py
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, OCHRE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A", "#5B7F3A"
W, H = 660, 380
CX, CY = 165, 235
X0, X1, Y0, Y1 = 400, 645, 310, 50
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def view(angle, r1, r2):
    """Dashed ray leaving the nucleus at an angle from the jet axis, towards an observer."""
    a = radians(angle)
    x1, y1, x2, y2 = CX + r1 * sin(a), CY - r1 * cos(a), CX + r2 * sin(a), CY - r2 * cos(a)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{INK}" stroke-width="1.6" '
               f'stroke-dasharray="5 4"/><path d="M0 0l-10 -4.5v9z" '
               f'transform="translate({x2 + 6 * sin(a):.1f} {y2 - 6 * cos(a):.1f}) rotate({angle - 90})"/>')
    return x2, y2


# --- Left: cross-section ---
for s in (-1, 1):  # jets, then torus in section
    out.append(f'<path d="M{CX} {CY}L{CX - 9} {CY + s * 118}H{CX + 9}z" fill="{BLUE}" fill-opacity="0.45"/>')
    out.append(f'<ellipse cx="{CX + s * 92}" cy="{CY}" rx="40" ry="32" fill="{OCHRE}" fill-opacity="0.4" '
               f'stroke="{OCHRE}"/>')
out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="40" ry="4.5" fill="{RED}"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="7" fill="{INK}"/>')
for x, y in ((-24, -16), (-33, 15), (22, 17), (32, -14), (-17, 22), (16, -21)):
    out.append(f'<circle cx="{CX + x}" cy="{CY + y}" r="3.2" fill="{INK}"/>')
for x, y in ((-42, -78), (-62, -98), (-26, -102), (28, -84), (-46, 82), (-28, 104), (34, 88), (56, 104)):
    out.append(f'<circle cx="{CX + x}" cy="{CY + y}" r="6" fill="none" stroke="{GREEN}" stroke-width="2"/>')
x, y = view(4, 122, 165)
text(x + 4, y - 16, "A: blazar")
x, y = view(38, 34, 172)
text(x + 14, y - 12, "B: type 1")
x, y = view(74, 45, 165)
text(x + 14, y - 11, "C: type 2")
text(CX - 92, CY + 5, "torus")
text(CX + 92, CY + 5, "torus")
text(CX - 66, CY - 110, "narrow-line", "end", GREEN)
text(CX - 76, CY - 94, "clouds", "end", GREEN)
text(CX + 18, CY + 128, "jet", "start", BLUE)
# labels with leaders for the small parts
out.append(f'<path d="M{CX - 26} {CY + 3}L{CX - 74} {CY + 66}M{CX + 24} {CY + 20}L{CX + 72} {CY + 60}" '
           f'stroke="{INK}" stroke-width="1"/>')
text(CX - 78, CY + 80, "disk", color=RED)
text(CX + 108, CY + 66, "broad-line")
text(CX + 108, CY + 82, "clouds")
text(20, 372, "schematic, not to scale", "start")


# --- Right: apparent speed ---
def px(t):
    return X0 + t / 90 * (X1 - X0)


def py(v):
    return Y0 - v / 8 * (Y0 - Y1)


for beta, color, dash in ((0.99, RED, ""), (0.9, BLUE, ' stroke-dasharray="7 4"')):
    ts = [t / 2 for t in range(0, 40)] + list(range(20, 91, 2))
    pts = " ".join(f"{px(t):.1f},{py(beta * sin(radians(t)) / (1 - beta * cos(radians(t)))):.1f}" for t in ts)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{X1}" stroke="{INK}" stroke-dasharray="2 3"/>')
ticks = "".join(f"M{px(t):.1f} {Y0}v5" for t in (0, 30, 60, 90))
ticks += "".join(f"M{X0} {py(v):.1f}h-5" for v in (0, 2, 4, 6, 8))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for t in (0, 30, 60, 90):
    text(px(t), Y0 + 20, f"{t}°")
for v in (0, 2, 4, 6, 8):
    text(X0 - 9, py(v) + 5, str(v), "end")
text((X0 + X1) / 2, Y0 + 42, "angle between jet and line of sight")
text(X0 - 15, 28, "apparent speed / speed of light", "start")
text(px(17), py(6.2), "true speed 0.99 c", "start", RED)
text(px(14), py(0.3), "0.9 c", "start", BLUE)
text(px(89), py(1) + 16, "speed of light", "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
