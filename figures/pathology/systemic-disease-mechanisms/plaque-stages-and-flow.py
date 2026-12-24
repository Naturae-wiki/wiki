"""Four cross-sections of an artery, from normal to ruptured plaque, and the largest flow an artery
can deliver against the narrowing of its diameter.

Model: resistances in units of the resting total. The segment has 0.001 when healthy and grows as
1/(1-d)^4; the small vessels beyond it have 0.999 at rest and 0.249 when fully dilated.
Drawings schematic, not to scale.
Used by content/pathology/systemic-disease-mechanisms/atherosclerosis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/systemic-disease-mechanisms/plaque-stages-and-flow.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE, SKY, SAND = "#f3ead9", "#c9d8e4", "#e2cfae"
W, H = 680, 480
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="middle", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    for i, line in enumerate(s.split("|")):
        o.append(f'<text x="{x}" y="{y + 15 * i}"{a}{f}{b}>{line}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, r=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def artery(x, y, big, lum, dx, wall=INK):
    """Outer wall of radius big, lumen of radius lum shifted by dx; the space between is the intima."""
    circle(x, y, big + 7, "#e9c9bf", wall, 1.5)
    circle(x, y, big, PALE, INK, 1.2)
    circle(x + dx, y, lum, "white", RED, 2.5)


Y = 108
artery(84, Y, 41, 38, 0)
text(84, Y + 4, "lumen")
artery(244, Y, 43, 36, 5)
for dy in (-20, -7, 6, 19):
    circle(206 + abs(dy) // 6, Y + dy, 5, "#f4dc8c", OCHRE, 1.5)
artery(412, Y, 54, 36, 14)
path(f"M374 {Y - 28}Q352 {Y} 374 {Y + 28}Q382 {Y} 374 {Y - 28}Z", OCHRE, 1.5, "#f4dc8c")
artery(588, Y, 54, 36, 14)
path(f"M552 {Y - 32}Q524 {Y} 552 {Y + 32}Q560 {Y + 20} 559 {Y}Q560 {Y - 20} 552 {Y - 32}", OCHRE, 1.5, "#f4dc8c")
path(f"M550 {Y - 8}H568Q596 {Y - 30} 616 {Y - 12}Q634 {Y + 8} 606 {Y + 22}Q582 {Y + 28} 568 {Y + 8}H550Z", RED, 1.5, "#c98a7c")
text(598, Y + 4, "clot")
for x, a, b in ((84, "Normal", "thin intima"), (244, "Fatty streak", "foam cells"),
                (412, "Plaque with thick cap", "wall bulges outwards,|lumen kept"),
                (588, "Rupture", "thin cap torn, core|meets the blood")):
    text(x, 26, a, bold=True)
    text(x, 188, b)
for x in (150, 310, 486):
    arrow(x, Y, x + 20, Y)
text(28, 224, "Maximal flow through an artery (flow at rest = 1)", "start", bold=True)
X0, Y0 = 70, 430


def pt(d, q):
    return round(X0 + 5.2 * d), round(Y0 - 45 * q)


path(f"M{X0} 240V{Y0}H600", INK, 1.5)
for d in range(0, 101, 20):
    x, y = pt(d, 0)
    path(f"M{x} {y}v5", INK, 1.2)
    text(x, y + 18, str(d))
for q in range(1, 5):
    x, y = pt(0, q)
    path(f"M{x} {y}h-5", INK, 1.2)
    text(x - 9, y + 4, str(q), "end")
text(330, 466, "narrowing of the diameter, %")
pts = [pt(d, 1 / (0.249 + 0.001 / (1 - d / 100) ** 4)) for d in list(range(0, 40, 10)) + list(range(40, 100, 4))] + [pt(100, 0)]
path("M" + "L".join(f"{x} {y}" for x, y in pts), BLUE, 3)
for q, s in ((3, "needed in heavy exercise"), (1, "needed at rest")):
    d = 100 * (1 - (0.001 / (1 / q - 0.249)) ** 0.25)
    x, y = pt(d, q)
    path(f"M{X0} {y}H{x}", INK, 1.2, "none", "5 4")
    path(f"M{x} {y}V{Y0}", INK, 1.2, "none", "2 3")
    circle(x, y, 4, RED, RED)
    text(x + 10, y - 4 if q == 3 else y - 6, f"limit at {d:.0f} %", "start", RED)
    text(X0 + 12, y + 16, s, "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
