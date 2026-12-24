"""Confounding by severity in an invented treatment comparison.

Left: the three variables. Right: risk of death of a group as a function of the proportion of severe
patients in it. The treatment halves the risk in both strata, but the treated group contains 80 %
severe patients and the untreated group 20 %, so the crude comparison points the other way.

Used by content/epidemiology-and-public-health/bias-and-causation/confounding.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/confounding-by-severity.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 390
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)

RISK = {"untreated": (0.04, 0.40), "treated": (0.02, 0.20)}   # mild, severe
SHARE = {"untreated": 0.2, "treated": 0.8}                    # proportion of severe patients


def crude(g, p):
    mild, severe = RISK[g]
    return (1 - p) * mild + p * severe


title(130, 26, "Three variables")
for x, y, w, s, t, c in ((70, 60, 120, "severity", "(confounder)", OCHRE), (10, 230, 100, "treatment", "(exposure)", BLUE),
                         (150, 230, 100, "death", "(outcome)", RED)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="8" fill="white" stroke="{c}" stroke-width="2"/>')
    text(x + w // 2, y + 19, s, "middle")
    text(x + w // 2, y + 35, t, "middle")
arrow(108, 106, 66, 226)
arrow(152, 106, 194, 226)
arrow(112, 252, 147, 252, INK, 1.8)
text(10, 160, "decides who")
text(10, 175, "is treated")
text(186, 160, "raises the")
text(186, 175, "risk")
text(130, 296, "effect to be", "middle")
text(130, 311, "measured", "middle")

X0, X1, Y0, Y1 = 330, 580, 320, 50
px = lambda p: round(X0 + (X1 - X0) * p)
py = lambda r: round(Y0 - (Y0 - Y1) * r / 0.45)
title(455, 26, "Risk of death and case mix")
path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.5)
for i in range(5):
    path(f"M{X0 - 5} {py(i / 10)}H{X0}", INK, 1.2)
    text(X0 - 9, py(i / 10) + 4, f"{i / 10:g}", "end")
for p in (0, 0.2, 0.5, 0.8, 1):
    path(f"M{px(p)} {Y0}v5", INK, 1.2)
    text(px(p), Y0 + 19, f"{p:g}", "middle")
text(455, Y0 + 40, "proportion of severe patients in the group", "middle")
for g, c, dash in (("untreated", RED, ""), ("treated", BLUE, ' stroke-dasharray="7 4"')):
    path(f"M{px(0)} {py(crude(g, 0))}L{px(1)} {py(crude(g, 1))}", c, 2.5, "none", dash)
    text(px(1) + 8, py(crude(g, 1)) + 4, g, "start", c)
a, b = (px(0.2), py(crude("untreated", 0.2))), (px(0.8), py(crude("treated", 0.8)))
path(f"M{a[0]} {a[1]}L{b[0]} {b[1]}", INK, 1.5, "none", ' stroke-dasharray="2 4"')
circle(a[0], a[1], 7, RED)
o.append(f'<rect x="{b[0] - 7}" y="{b[1] - 7}" width="14" height="14" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>')
text(a[0] - 38, a[1] - 51, "untreated:", "start", RED)
text(a[0] - 38, a[1] - 36, f"{crude('untreated', 0.2):.3f}", "start", RED)
path(f"M{a[0]} {a[1] - 29}V{a[1] - 9}", INK, 0.8)
text(b[0] - 26, b[1] + 38, f"treated: {crude('treated', 0.8):.3f}", "start", BLUE)
path(f"M{b[0]} {b[1] + 9}V{b[1] + 26}", INK, 0.8)
text(455, 382, "dotted: crude comparison; at equal case mix the treated line is lower", "middle", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
