"""Agonists of different efficacy in the two-state model, and three kinds of antagonism.

Used by content/pharmacology/pharmacodynamics/agonists-and-antagonists.md
Left: share of active receptors, ratio L0 = [R*]/[R] = 0.1 without ligand, preference
alpha = K/K* of 100, 10, 1 and 0.1. Right: effect proportional to agonist occupancy, alone,
with a competitive antagonist at 9 KB, and with 60 % of the receptors made inoperative.
All values are invented. Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/agonist-antagonist-curves.py
"""
from math import atan2, cos, log10, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 384
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


DASH = ' stroke-dasharray="7 4"'
DOTS = ' stroke-dasharray="2 4"'
LONG = ' stroke-dasharray="12 4 2 4"'


def axes(x0, y0, w, h, lo, hi, xname, yname, xlab=str, ylab="{:.0f}", ymax=100, ystep=25):
    """Frame with decades lo..hi (log10) on x and 0..ymax on y; returns the mapping functions."""
    X = lambda v: x0 + w * (log10(v) - lo) / (hi - lo)
    Y = lambda v: y0 + h - h * v / ymax
    path(f"M{x0} {y0}V{y0 + h}H{x0 + w}")
    for k in range(lo, hi + 1):
        x = round(X(10.0 ** k))
        path(f"M{x} {y0 + h}v5")
        text(x, y0 + h + 18, xlab(10.0 ** k), "middle", INK, ' font-size="11"')
    v = 0
    while v <= ymax:
        path(f"M{x0} {round(Y(v))}h-5")
        text(x0 - 8, Y(v) + 4, ylab.format(v), "end", INK, ' font-size="11"')
        v += ystep
    text(x0 + w / 2, y0 + h + 36, xname, "middle")
    text(x0 - 40, y0 - 10, yname)
    return X, Y


def grid(lo, hi, n=48):
    return [10 ** (lo + (hi - lo) * i / n) for i in range(n + 1)]


def num(v):
    return f"{v:g}"


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


L0 = 0.1


def active(x, alpha):
    return 100 * L0 * (1 + alpha * x) / (1 + x + L0 * (1 + alpha * x))


title(20, 20, "Ligands of different efficacy")
X, Y = axes(60, 62, 250, 250, -3, 3, "ligand / K", "active receptors, %", num)
xs = grid(-3, 3)
for alpha, name, c, dash, dy in ((100, "full agonist", RED, "", -8), (10, "partial agonist", OCHRE, DASH, -8),
                                 (1, "neutral antagonist", INK, DOTS, -8), (0.1, "inverse", BLUE, LONG, -4)):
    curve([(X(x), Y(active(x, alpha))) for x in xs], c, 2.2, dash)
    end = active(1000, alpha)
    text(310, Y(end) + dy, f"{name} {end:.0f} %", "end", c)
text(66, Y(42), "no ligand:")
text(66, Y(36), f"{active(0, 1):.0f} %")

title(360, 20, "One full agonist, two kinds of block")
X, Y = axes(400, 62, 260, 250, -2, 4, "agonist / KA", "effect, % of maximum", num)
xs = grid(-2, 4)
curve([(X(x), Y(100 * x / (1 + x))) for x in xs], RED)
curve([(X(x), Y(100 * x / (10 + x))) for x in xs], BLUE, 2.2, DASH)
curve([(X(x), Y(40 * x / (1 + x))) for x in xs], GREEN, 2.2, LONG)
text(X(1.1) - 9, Y(68), "agonist", "end", RED)
text(X(1.1) - 9, Y(62), "alone", "end", RED)
text(X(22), Y(58), "with a competitive", "start", BLUE)
text(X(22), Y(52), "antagonist at 9 KB", "start", BLUE)
text(X(12), Y(29), "60 % of the receptors", "start", GREEN)
text(X(12), Y(23), "out of action", "start", GREEN)
y = round(Y(50))
arrow(round(X(1)) + 4, y, round(X(10)) - 3, y)
text(X(3.2), Y(50) - 6, "×10", "middle")
text(340, 372, "Invented values. The effect at right is assumed proportional to agonist occupancy.", "middle",
     INK, ' font-size="11"')

save()
