"""Relaxation of a two-level system described by the Lindblad equation.

Left: decay at zero temperature. Single quantum-jump runs are steps that fall at random times; the
average of 200 runs follows exp(-t/T1). Right: x-z section of the Bloch ball in the rotating frame,
paths from the state + with 1/T2 = 1/(2 T1) + gamma_phi for gamma_phi = 0 and gamma_phi = 2/T1.
Used by content/quantum-mechanics/open-systems/lindblad-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/lindblad-relaxation.py
"""
from math import exp, hypot, log
from pathlib import Path
import random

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


random.seed(7)
JUMPS = [-log(1 - random.random()) for _ in range(200)]  # jump times in units of T1
SHOWN = tuple(zip((JUMPS[0], JUMPS[2], next(t for t in JUMPS if 1.8 < t < 2.4)),
                  (BLUE, INK, GREEN), ("7 4", "8 3 2 3", "2 3")))

# --- Left: runs and average ---
X0, X1, Y0, Y1 = 60, 325, 252, 40


def px(t):
    return X0 + (X1 - X0) * t / 4


def py(p):
    return Y0 - (Y0 - Y1) * p


path(f"M{X0} {Y1 - 6}V{Y0}H{X1}" + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(5))
     + "".join(f"M{X0} {py(i / 4):.1f}h-4" for i in range(5)))
for t in range(5):
    text(px(t), Y0 + 17, t)
for i in range(5):
    text(X0 - 8, py(i / 4) + 4, f"{i / 4:g}", "end")
text((X0 + X1) / 2, Y0 + 38, "time / T₁")
vtext(16, (Y0 + Y1) / 2, "excited population")
for k, (t, color, dash) in enumerate(SHOWN):
    y = py(1) - 5 + 4 * k  # small offsets keep the three runs apart
    path(f"M{X0} {y:.1f}H{px(t):.1f}V{Y0}", color, 1.3, dash)
curve([(px(i / 10), py(exp(-i / 10))) for i in range(41)], RED, "", 2.4)
for i in range(1, 17):
    t = i / 4
    dot(px(t), py(sum(j > t for j in JUMPS) / len(JUMPS)), INK, 2.8, "white")
path("M206 74h24", RED, 2.4)
text(236, 78, "Lindblad equation", "start", RED)
dot(218, 94, INK, 2.8, "white")
text(236, 98, "average of 200 runs", "start")
path("M206 114h24", BLUE, 1.3, "7 4")
text(236, 118, "single runs", "start", BLUE)

# --- Right: Bloch section ---
CX, CY, R = 530, 155, 112


def disc(x, z):
    return CX + R * x, CY - R * z


out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}"/>')
path(f"M{CX - R - 12} {CY}H{CX + R + 12}M{CX} {CY + R + 12}V{CY - R - 12}", INK, 0.6)
text(CX + R + 20, CY + 4, "x")
text(CX - 10, CY - R - 8, "z")
for g, color, dash in ((0, RED, ""), (2, BLUE, "7 4")):
    curve([disc(exp(-(0.5 + g) * i / 10), 1 - exp(-i / 10)) for i in range(81)], color, dash)
    for t in (0.5, 1, 2):
        dot(*disc(exp(-(0.5 + g) * t), 1 - exp(-t)), color, 3)
dot(*disc(1, 0), INK, 4, "white")
dot(*disc(0, 1), INK, 4)
text(CX + R + 15, CY - 9, "|+&gt;")
text(CX + 18, CY - R - 6, "|0&gt;")
text(CX + 18, CY + R + 15, "|1&gt;")
path("M386 308h24", RED, 2)
text(415, 312, "no phase noise", "start", RED)
path("M530 308h24", BLUE, 2, "7 4")
text(559, 312, "with phase noise", "start", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
