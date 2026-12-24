"""Grover search with N = 8 and one marked item.

Left: the state after k iterations in the plane of the marked state w and of the uniform
superposition r of all the others; it starts at the angle theta = arcsin(1/sqrt(8)) and turns by
2 theta per iteration. Right: success probability sin^2((2k + 1) theta).
Used by content/quantum-mechanics/quantum-information-and-computation/grover-algorithm.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/grover-rotation.py
"""
from math import asin, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def rect(x, y, w, h, color=INK, fill="white"):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"/>')


def dot(x, y, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


N = 8
THETA = asin(1 / sqrt(N))
STYLES = [(INK, "", "circle"), (GREEN, "2 3", ""), (BLUE, "", ""), (RED, "7 4", "")]

# --- Left: rotation in the plane ---
CX, CY, R = 178, 272, 172


def at(angle, r=1.0):
    return CX + R * r * cos(angle), CY - R * r * sin(angle)


path(f"M{CX - 150} {CY}H{CX + 186}M{CX} {CY + 14}V66")
arc = [at(0.04 * i) for i in range(68)]
path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in arc), INK, 0.7, "1 4")
for k, (color, dash, _) in enumerate(STYLES):
    angle = (2 * k + 1) * THETA
    x, y = at(angle)
    path(f"M{CX} {CY}L{x:.1f} {y:.1f}", color, 2, dash)
    dot(x, y, color, 4)
    lx, ly = at(angle, 1.08) if k < 3 else (x + 14, y - 5)
    text(lx, ly + 4, f"k = {k}", "end" if k == 2 else "start", color)
for a, b, r, s in ((0, THETA, 0.42, "θ"), (THETA, 3 * THETA, 0.36, "2θ"),
                   (3 * THETA, 5 * THETA, 0.36, "2θ"), (5 * THETA, 7 * THETA, 0.36, "2θ")):
    x1, y1 = at(a, r)
    x2, y2 = at(b, r)
    path(f"M{x1:.1f} {y1:.1f}A{R * r:.1f} {R * r:.1f} 0 0 0 {x2:.1f} {y2:.1f}")
    x, y = at((a + b) / 2, r + 0.07)
    text(x, y + 4, s)
text(CX, 56, "marked state |w&gt;")
text(CX + 186, CY + 18, "all the others |r&gt;", "end")

# --- Right: success probability ---
X0, X1, Y0, Y1 = 448, 664, 272, 40


def fx(k):
    return X0 + 8 + k / 7 * (X1 - X0 - 16)


def fy(p):
    return Y0 - p * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
for v in (0, 0.25, 0.5, 0.75, 1):
    path(f"M{X0} {fy(v):.1f}h-4")
    text(X0 - 7, fy(v) + 4, f"{v:g}", "end")
line = [(i / 10, sin((2 * i / 10 + 1) * THETA) ** 2) for i in range(71)]
path("M" + "L".join(f"{fx(k):.1f} {fy(p):.1f}" for k, p in line), INK, 1, "4 3")
path(f"M{X0} {fy(1 / N):.1f}H{X1}", GREEN, 1, "1 4")
for k in range(8):
    path(f"M{fx(k):.1f} {Y0}v4")
    text(fx(k), Y0 + 17, str(k))
    color = STYLES[k][0] if k < 4 else INK
    dot(fx(k), fy(sin((2 * k + 1) * THETA) ** 2), color, 4.5, color if k < 4 else "white")
text(fx(2) + 9, fy(0.945) - 4, "0.945", "start", BLUE)
text(X1, fy(1 / N) - 6, "guess: 1/8", "end", GREEN)
text((X0 + X1) / 2, 312, "number of iterations k")
out.append(f'<text transform="translate(406 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'success probability</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
