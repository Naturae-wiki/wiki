"""Potency against efficacy, and a Schild plot built from three shifted curves.

Used by content/pharmacology/pharmacodynamics/dose-response-relationship.md
Left: three invented drugs, Hill equation with n = 1. Right: an invented competitive antagonist
with KB = 5 nmol/L; log10(r - 1) against log10[B] for 10, 30 and 100 nmol/L.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/potency-efficacy-schild.py
"""
from math import log10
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


title(20, 20, "Potency and efficacy are different")
X, Y = axes(60, 62, 260, 250, -1, 5, "concentration, nmol/L", "effect, %", num)
xs = grid(-1, 5)
for name, ec50, emax, c, dash, lx, ly in (("A", 10, 100, RED, "", 60, 93), ("B", 1000, 100, BLUE, DASH, 9000, 80),
                                          ("C", 10, 40, OCHRE, LONG, 20000, 32)):
    curve([(X(x), Y(emax * x / (x + ec50))) for x in xs], c, 2.2, dash)
    text(X(lx), Y(ly), f"drug {name}", "end" if name == "A" else "start", c)
    x, y = round(X(ec50)), round(Y(emax / 2))
    path(f"M{x} {y}V312", c, 1, "none", DOTS)
    o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="white" stroke="{c}" stroke-width="2"/>')
text(X(10) - 9, Y(50) - 2, "EC50 = 10", "end", RED)
text(X(1000) + 9, Y(50) + 4, "EC50 = 1000", "start", BLUE)

title(370, 20, "Schild plot of an antagonist")
KB = 5.0
x0, y0, w, h = 420, 62, 230, 250
X = lambda u: x0 + w * (u + 9) / 2.5
Y = lambda v: y0 + h * (1.75 - v) / 2.5
path(f"M{x0} {y0}V{y0 + h}")
path(f"M{x0} {round(Y(0))}H{x0 + w}")
for v in (-0.5, 0, 0.5, 1, 1.5):
    path(f"M{x0} {round(Y(v))}h-5")
    text(x0 - 8, Y(v) + 4, num(v).replace("-", "−"), "end", INK, ' font-size="11"')
for u in (-9, -8, -7):
    path(f"M{round(X(u))} {round(Y(0))}v5")
    text(X(u) + (10 if u == -9 else 0), Y(0) + 18, str(u).replace("-", "−"), "middle", INK, ' font-size="11"')
text(x0 - 46, y0 - 10, "log(r − 1)")
text(x0 + w, Y(0) + 36, "log of antagonist in mol/L", "end")
path(f"M{round(X(-8.8))} {round(Y(-8.8 - log10(KB * 1e-9)))}L{round(X(-6.75))} {round(Y(-6.75 - log10(KB * 1e-9)))}", GREEN, 2.2)
for b in (10, 30, 100):
    r = 1 + b / KB
    x, y = X(log10(b * 1e-9)), Y(log10(r - 1))
    o.append(f'<circle cx="{round(x)}" cy="{round(y)}" r="5" fill="{GREEN}" stroke="{INK}"/>')
    text(x - 10, y - 6, f"r = {r:.0f}", "end")
pa2 = -log10(KB * 1e-9)
x, y = round(X(-pa2)), round(Y(0))
o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="white" stroke="{RED}" stroke-width="2"/>')
text(x0 + w, Y(-0.55), "open circle: line crosses", "end", RED)
text(x0 + w, Y(-0.7), f"zero at −pA2 = −{pa2:.2f}", "end", RED)
text(X(-7.35), Y(0.42), "slope 1", "start", GREEN)
text(340, 372, "Invented values throughout.", "middle", INK, ' font-size="11"')

save()
