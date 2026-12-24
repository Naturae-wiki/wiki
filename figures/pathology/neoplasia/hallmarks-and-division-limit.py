"""Hallmarks of cancer grouped by what they do, and why unlimited division matters.

Lower plot: division rounds to reach N = 1e9 cells from one cell when a fraction f of new cells
is lost in every round, n = ln(N) / ln(2 (1 - f)); the band marks 50 to 60 divisions.
Used by content/pathology/neoplasia/hallmarks-of-cancer.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/hallmarks-and-division-limit.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 485
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")

from math import log

cols = [(15, 210, "Keep dividing", BLUE, ["growth signals always on", "growth brakes ignored", "cell death resisted", "unlimited divisions"]),
        (235, 210, "Keep supplied", OCHRE, ["new blood vessels", "energy use rewired"]),
        (455, 210, "Spread and hide", RED, ["invasion and metastasis", "escape from immune attack"])]
for x, w, name, c, items in cols:
    o.append(f'<rect x="{x}" y="10" width="{w}" height="138" rx="8" fill="{c}" fill-opacity="0.08" stroke="{c}" stroke-width="1.6"/>')
    title(x + w // 2, 30, name, "middle", c)
    for i, s in enumerate(items):
        text(x + 14, 54 + 24 * i, f"• {s}")
o.append(f'<rect x="15" y="158" width="650" height="44" rx="8" fill="none" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="6 3"/>')
title(28, 185, "Enabled by:", "start", GREEN)
text(130, 185, "genome instability and mutation; inflammation that promotes the tumour")
for x in (120, 340, 560):
    arrow(x, 158, x, 149, GREEN, 1.8, 7)
X0, Y0, SX, SY = 80, 440, 760, 1.2  # pixels per unit f; pixels per round
LN = log(1e9)


def rounds(f):
    return LN / log(2 * (1 - f))


o.append(f'<rect x="{X0}" y="{round(Y0 - 60 * SY)}" width="380" height="{round(10 * SY)}" fill="{OCHRE}" fill-opacity="0.45"/>')
path(f"M{X0} {Y0 - 190}V{Y0}H{X0 + 390}", INK, 1.5)
path("M" + "L".join(f"{X0 + round(SX * i / 100)} {round(Y0 - SY * rounds(i / 100))}" for i in range(0, 40)), BLUE, 2.8)
path(f"M{X0 + SX // 2} {Y0}V{Y0 - 190}", RED, 1.6, "none", ' stroke-dasharray="5 4"')
for v in (0, 50, 100, 150):
    path(f"M{X0 - 5} {round(Y0 - SY * v)}h5")
    text(X0 - 9, round(Y0 - SY * v) + 4, str(v), "end")
for i in range(0, 51, 10):
    path(f"M{X0 + SX * i // 100} {Y0}v5")
    text(X0 + SX * i // 100, Y0 + 19, f"{i} %", "middle")
text(X0 + 190, Y0 + 38, "share of new cells lost in each round of division", "middle")
text(20, 234, "rounds of division from 1 to 10⁹ cells", "start", BLUE)
for f in (0, 0.3):
    x, y = X0 + round(SX * f), round(Y0 - SY * rounds(f))
    circle(x, y, 4, BLUE, BLUE)
    text(x + (8 if f == 0 else -6), y - (8 if f == 0 else 10), f"{rounds(f):.0f}", "start" if f == 0 else "end", BLUE, ' font-weight="bold"')
text(476, 300, "At 50 % loss the tumour", "start", RED)
text(476, 315, "never grows.", "start", RED)
text(476, 366, "Ochre band: about 50 to 60", "start")
text(476, 381, "divisions, where normal", "start")
text(476, 396, "human cells in culture stop.", "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
