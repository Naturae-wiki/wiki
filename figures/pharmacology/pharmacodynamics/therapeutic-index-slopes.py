"""Two drugs with the same therapeutic index and different spread between people.

Used by content/pharmacology/pharmacodynamics/therapeutic-index.md
Thresholds are log-normal: share responding = Phi(ln(D/D50)/sigma), ED50 = 10, TD50 = 100 units,
sigma = 0.3 (left) and 0.7 (right) for both curves. All values are invented.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/therapeutic-index-slopes.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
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


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"/>')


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


from math import erf, exp, log, sqrt

ED50, TD50, Z99 = 10.0, 100.0, 2.3263


def share(d, d50, s):
    return 50 * (1 + erf(log(d / d50) / s / sqrt(2)))


for x0, name, s in ((60, "Drug 1: people differ little", 0.3), (400, "Drug 2: people differ much", 0.7)):
    title(x0 - 40, 20, name)
    ed99, td1 = ED50 * exp(Z99 * s), TD50 * exp(-Z99 * s)
    a, b = sorted((ed99, td1))
    xa, xb = (round(x0 + 250 * log10(v) / 3) for v in (a, b))
    gap = ed99 < td1
    o.append(f'<rect x="{xa}" y="62" width="{xb - xa}" height="250" fill="{"#dfe8d3" if gap else "#f2dcd7"}"/>')
    X, Y = axes(x0, 62, 250, 250, 0, 3, "dose, arbitrary units, log scale", "responding, %", num)
    for v in (a, b):
        path(f"M{round(X(v))} 62V312", INK, 1, "none", DOTS)
    text(X(a), 56, "ED99" if gap else "TD1", "middle", INK, ' font-size="11"')
    text(X(b), 56, "TD1" if gap else "ED99", "middle", INK, ' font-size="11"')
    xs = grid(0, 3, 40)
    curve([(X(d), Y(share(d, ED50, s))) for d in xs], BLUE)
    curve([(X(d), Y(share(d, TD50, s))) for d in xs], RED, 2.2, DASH)
    for d50, c, lab in ((ED50, BLUE, "ED50"), (TD50, RED, "TD50")):
        x, y = round(X(d50)), round(Y(50))
        o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="white" stroke="{c}" stroke-width="2"/>')
        if d50 == ED50:
            text(x - 9, y + 4, lab, "end", c)
        else:
            text(x + 9, y + 4, lab, "start", c)
    text(X(6) - 8, Y(66), "benefit", "end", BLUE)
    text(X(190) + 6, Y(66), "harm", "start", RED)
    text(x0 + 125, 366, f"TD50/ED50 = {TD50 / ED50:.0f},  TD1/ED99 = {td1 / ed99:.2f}", "middle", INK,
         ' font-weight="bold"')
text(340, 388, "Invented values. Green: gap between ED99 and TD1. Pink: the two overlap.", "middle", INK, ' font-size="11"')

save()
