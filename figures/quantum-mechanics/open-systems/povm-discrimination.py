"""Unambiguous discrimination of |0> and |+> with a three-result POVM.

Left: Bloch vectors of the three effects E = (w 1 + w_vec . sigma) / 2 in the x-z plane, and the
closed triangle they form. Right: probability of each result for the pure state at polar angle
theta in the x-z plane, p = (w + w_vec . r) / 2.
Used by content/quantum-mechanics/open-systems/povm.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/povm-discrimination.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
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


C = 1 / (1 + 1 / sqrt(2))  # largest weight that keeps the inconclusive effect positive
EFFECTS = (("0", (C, -C, 0.0), RED, ""), ("+", (C, 0.0, -C), BLUE, "7 4"),
           ("?", (2 - 2 * C, C, C), GREEN, "2 3"))  # name, (w, w_x, w_z), colour, dashes

# --- Left: Bloch disc ---
CX, CY, R = 150, 165, 110


def disc(x, z):
    return CX + R * x, CY - R * z


out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}"/>')
path(f"M{CX - R - 12} {CY}H{CX + R + 12}M{CX} {CY + R + 12}V{CY - R - 12}", INK, 0.6)
text(CX + R + 20, CY + 4, "x")
text(CX - 10, CY - R - 8, "z")
for name, (_, wx, wz), color, dash in EFFECTS:
    arrow(CX, CY, *disc(wx, wz), color, 2.4, dash)
for (x, z), label, dx, dy in (((0, 1), "|0&gt;", 18, -6), ((1, 0), "|+&gt;", 14, -9),
                              ((0, -1), "|1&gt;", 18, 14), ((-1, 0), "|−&gt;", -15, -9)):
    dot(*disc(x, z), INK, 4)
    text(disc(x, z)[0] + dx, disc(x, z)[1] + dy, label)
text(CX - 45, CY - 9, "effect 0", color=RED)
text(CX - 8, CY + 45, "effect +", "end", BLUE)
text(CX + 32, CY - 66, "effect ?", "middle", GREEN)
# the three arrows laid end to end
S = 62
x0, y0 = 318, 292
arrow(x0, y0, x0 + S * C, y0 - S * C, GREEN, 1.8, "2 3")
arrow(x0 + S * C, y0 - S * C, x0, y0 - S * C, RED, 1.8)
arrow(x0, y0 - S * C, x0, y0, BLUE, 1.8, "7 4")
text(x0 + 16, y0 + 17, "sum = 0")

# --- Right: probabilities ---
X0, X1, Y0, Y1 = 425, 660, 262, 40


def px(deg):
    return X0 + (X1 - X0) * deg / 180


def py(p):
    return Y0 - (Y0 - Y1) * p


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(d):.1f} {Y0}v4" for d in range(0, 181, 45))
     + "".join(f"M{X0} {py(i / 4):.1f}h-4" for i in range(5)))
path(f"M{px(90):.1f} {Y1}V{Y0}", INK, 0.6, "3 3")
for d in range(0, 181, 45):
    text(px(d), Y0 + 17, f"{d}°")
for i in range(5):
    text(X0 - 8, py(i / 4) + 4, f"{i / 4:g}", "end")
text((X0 + X1) / 2, Y0 + 38, "polar angle θ of the state")
vtext(X0 - 44, (Y0 + Y1) / 2, "probability of the result")
for name, (w, wx, wz), color, dash in EFFECTS:
    curve([(px(d), py((w + wx * sin(d * pi / 180) + wz * cos(d * pi / 180)) / 2))
           for d in range(0, 181, 4)], color, dash)
    for d in (0, 90):
        p = (w + wx * sin(d * pi / 180) + wz * cos(d * pi / 180)) / 2
        dot(px(d), py(p), color, 3.2, "white")
text(px(0) + 4, Y1 - 10, "state |0&gt;")
text(px(90), Y1 - 10, "state |+&gt;")
text(px(180) + 12, Y1 - 10, "state |1&gt;", "end")
text(px(60), py(0.9), "result ?", "middle", GREEN)
text(px(177), py(0.64), "result +", "end", BLUE)
text(px(30), py(0.23), "result 0", "start", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
