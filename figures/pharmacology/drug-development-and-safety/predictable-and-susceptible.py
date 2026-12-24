"""Predictable (type A) and idiosyncratic (type B) reactions as dose-risk curves, and the abacavir example.

Used by content/pharmacology/drug-development-and-safety/adverse-drug-reactions.md.
Top: invented curves, risk = s * Phi(ln(C/C50)/sigma). Bottom: 5.6 % carriers and 47.9 % reacting among them (PREDICT-1).
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/drug-development-and-safety/predictable-and-susceptible.py
"""
from math import atan2, cos, log, log10, sin
from statistics import NormalDist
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


PHI = NormalDist().cdf
risk = lambda c, s, c50, sg: s * PHI(log(c / c50) / sg)
title(20, 24, "Two shapes of risk (invented curves)")
for x0, head, s, c50, sg, top, ticks, col, note in (
        (60, "Type A: everyone, sooner or later", 1, 100, 0.5, 1, ("0", "50", "100 %"), BLUE, ("risk climbs steeply", "through and above", "the usual range")),
        (400, "Type B: a susceptible few", 0.027, 2, 0.5, 0.04, ("0", "2", "4 %"), RED, ("flat in the usual range:", "2.7 % are susceptible"))):
    X = lambda c: x0 + 120 * log10(c)
    Y = lambda p: 210 - 130 * p / top
    rect(X(20), 80, X(80) - X(20), 130, "#e8eef3", "#e8eef3", 1)
    title(x0, 48, head, "start", col)
    path(f"M{x0} 80V210H{x0 + 240}")
    for k, t in enumerate(ticks):
        text(x0 - 6, Y(top * k / 2) + 4, t, "end")
    for c in (1, 10, 100):
        path(f"M{round(X(c))} 210v5")
        text(X(c), 228, str(c), "middle")
    path("M" + "L".join(f"{round(X(10 ** (k / 20)))} {round(Y(risk(10 ** (k / 20), s, c50, sg)))}" for k in range(41)), col, 2.6)
    text(X(40), 74, "usual range", "middle")
    text(x0 + 120, 248, "concentration (arbitrary units, logarithmic)", "middle")
    for k, t in enumerate(note):
        text(x0 + (8 if top == 1 else 72), (100 if top == 1 else 160) + 16 * k, t, "start", col)
path("M20 268H660", INK, 1)
title(20, 292, "Abacavir: 1000 people like those in the PREDICT-1 trial")
car = round(1000 * 0.056)
rea = round(1000 * 0.056 * 0.479)
rect(20, 306, 640, 30, "white")
w = 640 * car / 1000
rect(660 - w, 306, w, 30, "#f3ead9")
text(320, 326, f"{1000 - car} without HLA-B*57:01: no confirmed reaction", "middle")
path(f"M{round(660 - w)} 336L60 384M660 336V384", INK, 1, "none", DASH)
sc = 600 / car
rect(60, 384, rea * sc, 40, RED)
rect(60 + rea * sc, 384, (car - rea) * sc, 40, "#f3ead9")
text(60 + rea * sc / 2, 409, f"{rea} react", "middle", "white", B)
text(60 + (rea + car) * sc / 2, 409, f"{car - rea} do not", "middle", INK, B)
text(360, 446, f"the {car} carriers, enlarged", "middle")
text(20, 478, f"All {rea} reactions (2.7 % of 1000) fall among the carriers, yet about half of the carriers do not react.")
save()
