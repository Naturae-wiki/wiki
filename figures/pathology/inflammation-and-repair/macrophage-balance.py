"""Macrophages in inflamed tissue when the influx stops, persists, or persists with slower exit.

Model: dM/dt = I - k M, with M in units of one day's influx and t in days.
Used by content/pathology/inflammation-and-repair/chronic-inflammation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/macrophage-balance.py
"""
from pathlib import Path

W, H = 690, 375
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


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")

from math import exp

X0, Y0, SX, SY = 70, 320, 27, 62  # origin; pixels per day; pixels per unit
K, STOP, END = 0.5, 3, 14


def m(t, k, stop=None):
    if stop is None or t <= stop:
        return (1 - exp(-k * t)) / k
    return m(stop, k) * exp(-k * (t - stop))


def curve(k, stop, c, dash):
    pts = [(X0 + SX * i / 2, Y0 - SY * m(i / 2, k, stop)) for i in range(2 * END + 1)]
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, 2.8, "none", dash)


o.append(f'<rect x="{X0}" y="{Y0 - 270}" width="{SX * STOP}" height="270" fill="{OCHRE}" fill-opacity="0.13"/>')
path(f"M{X0} {Y0 - 270}V{Y0}H{X0 + SX * END + 10}", INK, 1.5)
for v in range(5):
    path(f"M{X0 - 5} {Y0 - SY * v}h5")
    text(X0 - 10, Y0 - SY * v + 4, str(v), "end")
for d in range(0, END + 1, 2):
    path(f"M{X0 + SX * d} {Y0}v5")
    text(X0 + SX * d, Y0 + 20, str(d), "middle")
text(X0 + SX * END // 2, Y0 + 40, "days since the start", "middle")
text(20, 30, "macrophages in the tissue (units of one day's influx)", "start")
curve(K, STOP, GREEN, "")
curve(K, None, BLUE, ' stroke-dasharray="8 4"')
curve(K / 2, None, RED, ' stroke-dasharray="2 4"')
text(X0 + 40, 68, "all three", "middle", OCHRE)
text(X0 + 40, 83, "recruit", "middle", OCHRE)
XR = 470
title(XR, 88, "Exit halved too", "start", RED)
text(XR, 104, "dotted: tends to 4, still rising", "start", RED)
title(XR, 186, "Cause persists", "start", BLUE)
text(XR, 202, "dashed: levels off at 2", "start", BLUE)
title(XR, 288, "Cause removed on day 3", "start", GREEN)
text(XR, 304, f"solid: peak {m(3, K):.2f}, then halves", "start", GREEN)
text(XR, 319, f"every {0.6931 / K:.1f} days", "start", GREEN)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
