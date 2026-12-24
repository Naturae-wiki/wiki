"""Glucocorticoids: action in the cell, suppression of the adrenal axis, fall of a cytokine mRNA.

Used by content/pharmacology/anti-inflammatory-drugs/anti-inflammatory-glucocorticoids.md.
Top: schemes, not to scale. Bottom: dM/dt = s - k M with M = 100 % at the start and a half-life of
60 min; dashed, synthesis cut to 20 %; solid, synthesis cut to 20 % and half-life halved.
The numbers are illustrative.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/anti-inflammatory-drugs/glucocorticoid-action.py
"""
from math import atan2, cos, exp, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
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


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def block(x1, y1, x2, y2, c=RED, w=2.2, h=7):
    """Line ending in a bar: inhibition."""
    a = atan2(y2 - y1, x2 - x1)
    dx, dy = round(h * sin(a)), round(-h * cos(a))
    path(f"M{x1} {y1}L{x2} {y2}M{x2 - dx} {y2 - dy}L{x2 + dx} {y2 + dy}", c, w)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


DASH = ' stroke-dasharray="7 4"'
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


PALE = "#f3ead9"
CELL = "#e8eef3"


def steroid(x, y):
    path(f"M{x} {y - 7}L{x + 7} {y}L{x} {y + 7}L{x - 7} {y}Z", INK, 1.2, OCHRE)


def receptor(x, y):
    path(f"M{x - 14} {y - 12}H{x - 7}L{x} {y - 2}L{x + 7} {y - 12}H{x + 14}V{y + 12}H{x - 14}Z", INK, 1.5, "#9db8ca")


title(14, 20, "In the cell")
rect(14, 52, 400, 222, CELL, INK, 2, 26)
rect(100, 122, 302, 140, "white", INK, 1.5, 20, DASH)
steroid(48, 34)
text(62, 38, "glucocorticoid")
arrow(48, 44, 48, 74)
receptor(48, 100)
steroid(48, 90)
text(72, 92, "receptor in the cytosol,")
text(72, 107, "freed from its chaperones")
path("M48 116V186", INK, 1.8)
arrow(48, 186, 94, 186)
text(390, 138, "nucleus", "end")
arrow(112, 186, 148, 170, GREEN)
arrow(112, 194, 148, 222, RED)
text(156, 160, "two receptors on DNA (GRE)")
text(156, 176, "ON: IκBα, GILZ, DUSP1, TTP", "start", GREEN, B)
path("M156 184H384", INK, 3)
text(156, 216, "receptor on NF-κB or AP-1")
text(156, 232, "OFF: TNF, IL-1, IL-6, COX-2", "start", RED, B)
path("M156 240H384", INK, 3)
title(440, 20, "In the adrenal axis")
for y, a in ((34, "hypothalamus"), (108, "pituitary"), (182, "adrenal cortex")):
    rect(440, y, 116, 30, PALE, INK, 1.5, 6)
    text(498, y + 20, a, "middle")
arrow(498, 64, 498, 105)
text(490, 89, "CRH", "end")
arrow(498, 138, 498, 179)
text(490, 163, "ACTH", "end")
arrow(498, 212, 498, 246)
text(498, 263, "cortisol", "middle")
path("M640 190V49", RED, 2.2)
block(640, 49, 562, 49)
block(640, 123, 562, 123)
steroid(640, 200)
text(672, 222, "synthetic", "end")
text(672, 237, "glucocorticoid", "end")
text(572, 141, "less", "start", RED)
text(572, 156, "ACTH:", "start", RED)
text(572, 171, "cortex", "start", RED)
text(572, 186, "shrinks", "start", RED)
path("M14 288H666", INK, 1)
title(14, 310, "Messenger RNA of a cytokine after the drug arrives (model)")
X = lambda t: 70 + t * 72
Y = lambda m: 466 - m * 1.4
path(f"M70 322V466H{X(5)}", INK, 1.5)
for t in range(6):
    path(f"M{X(t)} 466v5", INK)
    text(X(t), 484, f"{t} h", "middle")
for m in (10, 20, 50, 100):
    path(f"M65 {Y(m):.0f}h5", INK)
    text(60, Y(m) + 4, f"{m} %", "end")
k = 0.693147
curve([(X(t / 10), Y(20 + 80 * exp(-k * t / 10))) for t in range(0, 51, 2)], BLUE, 2.4, DASH)
curve([(X(t / 10), Y(10 + 90 * exp(-2 * k * t / 10))) for t in range(0, 51, 2)], RED, 2.4)
path("M452 350h30", BLUE, 2.4, "none", DASH)
text(490, 354, "synthesis cut to 20 %")
path("M452 380h30", RED, 2.4)
text(490, 384, "synthesis cut to 20 %")
text(490, 399, "and life halved")
save()
