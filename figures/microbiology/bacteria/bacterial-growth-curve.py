"""Idealised growth curve of a batch culture: viable and total counts on a logarithmic scale, and a linear view.

Invented parameters: lag 2 h, generation time 30 min, growth from 1e4 to 1e9 cells per mL, stationary phase
until 24 h, then the viable count halves every 2 h. Corners are left sharp on purpose.

Used by content/microbiology/bacteria/bacterial-growth-curve.md.

Writes a small hand-built SVG next to this script.
Run: python figures/microbiology/bacteria/bacterial-growth-curve.py
"""
from math import log, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


LAG, G, N0, NMAX, T_DEATH, HALF, T_END = 2, 0.5, 1e4, 1e9, 24, 2, 40
T_STAT = LAG + G * log(NMAX / N0) / log(2)
print(f"doublings {(T_STAT - LAG) / G:.2f}, stationary from {T_STAT:.2f} h")


def viable(t):
    if t < LAG:
        return N0
    if t < T_STAT:
        return N0 * 2 ** ((t - LAG) / G)
    return NMAX * 2 ** (-max(0, t - T_DEATH) / HALF)


X0, Y0, KX, KY = 60, 300, 10, 38


def pt(t, n):
    return f"{X0 + round(KX * t)} {Y0 - round(KY * (log10(n) - 3))}"


title(20, 24, "Logarithmic scale: cells per mL")
for e in range(3, 10):
    path(f"M{X0} {Y0 - KY * (e - 3)}h400", INK, 1.5 if e == 3 else 0.4, extra="" if e == 3 else ' stroke-dasharray="3 3"')
    text(X0 - 6, Y0 - KY * (e - 3) + 4, "10" + "³⁴⁵⁶⁷⁸⁹"[e - 3], "end")
for t in range(0, 41, 8):
    text(X0 + KX * t, 318, t, "middle")
text(260, 338, "time (hours)", "middle")
for t in (LAG, T_STAT, T_DEATH):
    path(f"M{X0 + round(KX * t)} 48V300", INK, 1)
for t, s in ((1, "lag"), (6.2, "exponential"), (17, "stationary"), (32, "death")):
    text(X0 + KX * t, 44, s, "middle", extra=' font-size="11"')
path("M" + "L".join(pt(t, viable(t)) for t in (0, LAG, T_STAT, T_DEATH, T_END)), BLUE, 3)
path("M" + "L".join(pt(t, NMAX) for t in (T_DEATH, T_END)), OCHRE, 2.5, extra=' stroke-dasharray="7 4"')
text(448, 88 , "total", "end", OCHRE, ' font-weight="bold"')
text(350, 132, "viable", "end", BLUE, ' font-weight="bold"')

title(500, 24, "Linear scale")
LX, LY = 510, 200


def lp(t):
    return f"{LX + round(14 * t)} {LY - round(140 * viable(t) / NMAX)}"


path(f"M{LX} 50V{LY}h150", INK, 1.5)
path("M" + "L".join(lp(0.25 * k) for k in range(0, 42)) + "L" + lp(T_STAT), BLUE, 3)
for t in (0, 5, 10):
    text(LX + 14 * t, LY + 17, t, "middle")
text(585, 236, "time (hours)", "middle")
for i, s in enumerate(("same culture, first 10 h:", "nothing seems to happen", "until about 8 h, yet the", "cells have been doubling", "since hour 2")):
    text(500, 262 + 16 * i, s, extra=' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
