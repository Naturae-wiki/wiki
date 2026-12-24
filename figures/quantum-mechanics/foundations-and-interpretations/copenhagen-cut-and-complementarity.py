"""The movable cut and quantitative complementarity.

Left: chain from object to observer with two allowed positions of the cut and one forbidden position.
Right: fringe visibility V = s and path distinguishability D = sqrt(1 - s^2) against the overlap s
of the two marker states.
Used by content/quantum-mechanics/foundations-and-interpretations/copenhagen-interpretation.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/copenhagen-cut-and-complementarity.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", size=12, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none"{extra}/>')


# --- Left: the chain ---
text(165, 20, "Where may the cut be placed?", extra=' font-weight="bold"')
BOXES = [("object", "two paths"), ("marker", "one atom"), ("detector", "many atoms"), ("record", "read by us")]
for i, (a, b) in enumerate(BOXES):
    x = 8 + 82 * i
    out.append(f'<rect x="{x}" y="100" width="68" height="52" rx="5" fill="white" stroke="{INK}" '
               'stroke-width="1.4"/>')
    text(x + 34, 122, a)
    text(x + 34, 140, b, size=10)
    if i < 3:
        path(f"M{x + 68} 126h14", INK, 1.4)
for i, color, dash, w1, w2 in ((0, RED, ' stroke-dasharray="3 3"', "wrong", "if s ≠ 0"), (1, BLUE, "", "cut A", ""),
                               (2, BLUE, "", "cut B", "")):
    x = 83 + 82 * i
    path(f"M{x} 74V178", color, 2.4, dash)
    text(x, 66, w1, color)
    if w2:
        text(x, 194, w2, color)
text(206, 194, "same predictions", BLUE)
text(44, 222, "quantum state", size=11)
text(286, 222, "classical terms", size=11)
path("M92 218H232M98 214l-6 4l6 4M226 214l6 4l-6 4")

# --- Right: V and D ---
X, Y = (lambda s: 405 + s * 240), (lambda v: 252 - v * 208)
text(525, 20, "Fringes against path knowledge", extra=' font-weight="bold"')
path(f"M{X(0)} {Y(1):.1f}V{Y(0):.1f}H{X(1):.1f}")
for i in range(6):
    v = i / 5
    path(f"M{X(v):.1f} {Y(0):.1f}v4M{X(0)} {Y(v):.1f}h-4")
    text(X(v), Y(0) + 18, f"{v:.1f}")
    text(X(0) - 8, Y(v) + 4, f"{v:.1f}", anchor="end")
text(525, 290, "overlap s of the two marker states")
path(f"M{X(0)} {Y(0):.1f}L{X(1):.1f} {Y(1):.1f}", BLUE, 2)
path("M" + "L".join(f"{X(sin(a)):.1f} {Y(cos(a)):.1f}" for a in (pi / 2 * i / 45 for i in range(46))),
     RED, 2, ' stroke-dasharray="7 4"')
path(f"M{X(0.6):.1f} {Y(0):.1f}V{Y(0.8):.1f}", INK, 1, ' stroke-dasharray="2 3"')
out.append(f'<circle cx="{X(0.6):.1f}" cy="{Y(0.6):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(f'<rect x="{X(0.6) - 4:.1f}" y="{Y(0.8) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
text(X(0.62), Y(0.5), "V = 0.6", BLUE, "start")
text(X(0.63), Y(0.83), "D = 0.8", RED, "start")
text(X(0.03), Y(0.8), "distinguishability D", RED, "start", 11)
text(X(0.05), Y(0.32), "visibility V", BLUE, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
