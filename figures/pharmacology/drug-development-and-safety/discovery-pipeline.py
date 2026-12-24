"""Stages from target to candidate, and what a screen of 100 000 compounds returns.

Used by content/pharmacology/drug-development-and-safety/drug-discovery-and-preclinical-testing.md.
Bottom: illustrative screen, 100 true actives among 100 000, 80 % of actives and 0.5 % of inactives flagged;
flagged compounds are repeated once with independent errors. Counts rounded.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/drug-development-and-safety/discovery-pipeline.py
"""
from math import atan2, cos, log10, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 520
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{round(x)}" cy="{round(y)}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


DASH = ' stroke-dasharray="7 4"'
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


PALE = "#f3ead9"
CELL = "#e8eef3"
title(20, 28, "From an idea to a candidate")
cols = ((20, "Target", "which protein,", "and does it", "matter?"), (152, "Screen", "which of many", "compounds act", "on it?"),
        (284, "Hit to lead", "are they real?", "which series", "to follow?"), (416, "Optimise", "potency,", "selectivity,", "ADME, safety"),
        (548, "Preclinical", "cells and", "animals: PK,", "toxicity"))
for i, (x, t, a, b, c) in enumerate(cols):
    rect(x, 44, 112, 100, PALE if i == 4 else CELL, INK, 1.5, 8)
    title(x + 56, 64, t, "middle")
    for k, s in enumerate((a, b, c)):
        text(x + 56, 87 + 17 * k, s, "middle")
    if i < 4:
        arrow(x + 112, 94, x + 130, 94)
path("M604 144V172H208V150", RED, 1.8, "none", DASH)
arrow(208, 160, 208, 146, RED)
text(406, 190, "failure sends the work back", "middle", RED)
path("M20 208H660", INK, 1)
title(20, 230, "What a screen returns (invented numbers)")
total = 1e5
act = 100
rows = (("Library", act, total - act), ("Flagged once", 0.8 * act, 0.005 * (total - act)),
        ("Flagged twice", 0.64 * act, 0.005**2 * (total - act)))
for x, s in ((20, "Stage"), (150, "True actives"), (262, "Inactives")):
    text(x, 254, s, "start", INK, B)
text(400, 254, "Share of true actives", "start", INK, B)
for i, (s, a, n) in enumerate(rows):
    y = 286 + 38 * i
    text(20, y, s)
    text(190, y, f"{a:.0f}", "middle", BLUE, B)
    text(292, y, f"{n:,.0f}".replace(",", " ") if n > 9 else f"{n:.1f}", "middle", RED)
    p = a / (a + n)
    rect(400, y - 14, 180, 20, "white", INK, 1.2)
    rect(400, y - 14, max(1, 180 * p), 20, BLUE, INK, 1.2)
    text(590, y, f"{100 * p:.1f} %" if p < 0.01 else f"{100 * p:.0f} %")
path("M20 388H660", INK, 1)
title(20, 410, "Margin of exposure in animals (free drug, invented numbers)")
X = lambda c: 120 + 130 * log10(c / 1)
path(f"M120 478H{round(X(3000))}", INK, 1.8)
for e, s in ((0, "1"), (1, "10"), (2, "100"), (3, "1000")):
    path(f"M{X(10**e)} 478v5")
    text(X(10**e), 496, s, "middle")
text(340, 513, "unbound concentration in plasma (nmol/L), logarithmic", "middle")
for c, s, s2, col in ((20, "20: needed", "for the effect", BLUE), (600, "600: highest without", "harm seen", GREEN)):
    circle(X(c), 478, 5, col, INK, 1.2)
    text(X(c), 438, s, "middle", col)
    text(X(c), 453, s2, "middle", col)
arrow(X(20) + 8, 467, X(600) - 8, 467)
text((X(20) + X(600)) / 2, 462, "30-fold", "middle", INK, B)
save()
