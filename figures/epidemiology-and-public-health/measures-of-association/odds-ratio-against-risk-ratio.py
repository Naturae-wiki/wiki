"""Odds ratio that belongs to a fixed risk ratio, as a function of the risk in the unexposed.

OR = RR (1 - R0) / (1 - RR R0), on a logarithmic vertical axis, for RR = 3, 2, 1.5 and 0.5.

Used by content/epidemiology-and-public-health/measures-of-association/odds-ratio.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/measures-of-association/odds-ratio-against-risk-ratio.py
"""
from math import atan2, cos, log, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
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

X0, X1, Y0, Y1 = 70, 520, 340, 40      # plot frame
XM, LO, HI = 0.5, 0.25, 16             # largest baseline risk, ends of the vertical axis


def odds_ratio(rr, r0):
    r1 = rr * r0
    return r1 / (1 - r1) / (r0 / (1 - r0))


def px(r0):
    return round(X0 + (X1 - X0) * r0 / XM)


def py(v):
    return round(Y0 - (Y0 - Y1) * log(v / LO) / log(HI / LO))


path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.5)
for v in (0.25, 0.5, 1, 2, 4, 8, 16):
    path(f"M{X0 - 5} {py(v)}H{X0}", INK, 1.2)
    text(X0 - 9, py(v) + 4, f"{v:g}", "end")
for i in range(6):
    path(f"M{px(i / 10)} {Y0}v5", INK, 1.2)
    text(px(i / 10), Y0 + 20, f"{i / 10:g}", "middle")
text((X0 + X1) // 2, Y0 + 42, "risk in the unexposed, R₀", "middle")
text(20, 24, "ratio (logarithmic scale)")
path(f"M{X0} {py(1)}H{X1}", INK, 1)
text(X1 + 8, py(1) + 4, "no association")
# shaded region where the outcome is rare
o.insert(1, f'<rect x="{X0}" y="{Y1}" width="{px(0.05) - X0}" height="{Y0 - Y1}" fill="#e6ecdc"/>')
text(px(0.05) + 6, Y0 - 10, "green band: outcome rare (below 5 %)", "start", GREEN)
for rr, c in ((3, RED), (2, OCHRE), (1.5, GREEN), (0.5, BLUE)):
    pts = []
    for i in range(0, 101):
        r0 = 0.001 + i * (XM - 0.001) / 100
        if rr * r0 < 0.999 and odds_ratio(rr, r0) <= HI:
            pts.append((px(r0), py(odds_ratio(rr, r0))))
    keep = pts[::4] + [pts[-1]]
    path("M" + "L".join(f"{x} {y}" for x, y in keep), c, 2.5)
    end = min(1 / rr, XM)
    path(f"M{X0} {py(rr)}H{px(end)}", c, 1.5, "none", ' stroke-dasharray="6 4"')
    text(px(end) + 8, py(rr) + 4, f"RR = {rr:g}", "start", c)
text(px(0.3) + 6, py(13), "OR for RR = 3", "start", RED)
text(px(0.47) + 14, py(11), "OR for RR = 2", "start", OCHRE)
text(px(0.5) + 8, py(odds_ratio(1.5, 0.5)) + 4, "OR for RR = 1.5", "start", GREEN)
text(px(0.5) + 8, py(odds_ratio(0.5, 0.5)) + 12, "OR for RR = 0.5", "start", BLUE)
text(X1, 24, "solid: odds ratio; dashed: risk ratio", "end")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
