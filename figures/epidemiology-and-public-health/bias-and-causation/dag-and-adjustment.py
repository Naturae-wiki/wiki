"""A causal diagram and the coefficient obtained with four choices of adjustment.

Invented linear model, all variables with independent noise: E = 0.6 C + noise (variance of E is 1),
M = 0.5 E + noise, D = 0.1 E + 0.4 M + 0.5 C + noise (variance of D given E and C is 1),
S = E + D + noise of variance 1. The total effect of E on D is 0.1 + 0.5 * 0.4 = 0.3.

Used by content/epidemiology-and-public-health/bias-and-causation/causal-diagrams.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/dag-and-adjustment.py
"""
from math import atan2, cos, sin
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


def circle(x, y, r=6, fill="white", c=INK):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')


def square(x, y, fill, r=6):
    o.append(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


CE, CD, EM, MD, ED = 0.6, 0.5, 0.5, 0.4, 0.1
TOTAL = ED + EM * MD
K = 1 / (1 + 1)                                           # share of D's surprise in S that is due to D
CASES = (("nothing", TOTAL + CE * CD, "back door open", RED), ("C", TOTAL, "correct", BLUE),
         ("C and M", ED, "mediator fixed", RED),
         ("C and S", TOTAL - K * (1 + TOTAL), "collider opened", RED))
title(160, 26, "The assumed causes")
NODES = {"C": (160, 72, OCHRE, "common cause"), "E": (50, 200, BLUE, "exposure"), "M": (160, 158, GREEN, "mediator"),
         "D": (270, 200, RED, "outcome"), "S": (160, 325, INK, "collider")}


def edge(a, b, s, dx, dy):
    (x1, y1), (x2, y2) = NODES[a][:2], NODES[b][:2]
    t = atan2(y2 - y1, x2 - x1)
    arrow(round(x1 + 21 * cos(t)), round(y1 + 21 * sin(t)), round(x2 - 23 * cos(t)), round(y2 - 23 * sin(t)))
    text((x1 + x2) // 2 + dx, (y1 + y2) // 2 + dy, s, "middle")


edge("C", "E", CE, -16, -4)
edge("C", "D", CD, 18, -4)
edge("E", "M", EM, 2, -8)
edge("M", "D", MD, -2, -8)
edge("E", "S", 1, -12, 12)
edge("D", "S", 1, 12, 12)
edge("E", "D", ED, 0, 16)
for n, (x, y, c, s) in NODES.items():
    circle(x, y, 19, "white", c)
    text(x, y + 5, n, "middle", c, ' font-weight="bold" font-size="14"')
text(160, 45, "common cause", "middle")
text(36, 236, "exposure", "middle", INK, ' font-size="11"')
text(288, 236, "outcome", "middle", INK, ' font-size="11"')
text(160, 133, "mediator", "middle", INK, ' font-size="11"')
text(160, 361, "common effect", "middle")
X0, X1 = 430, 650
px = lambda v: round(X0 + (X1 - X0) * (v + 0.5) / 1.2)
title(520, 26, "Slope of D on E after adjusting for")
path(f"M{X0} 340H{X1}")
for v in (-0.4, -0.2, 0, 0.2, 0.4, 0.6):
    path(f"M{px(v)} 340v5", INK, 1.2)
    text(px(v), 359, f"{v:g}".replace("-", "\u2212"), "middle")
path(f"M{px(0)} 50V340", INK, 0.8)
path(f"M{px(TOTAL)} 50V340", GREEN, 2, "none", ' stroke-dasharray="6 4"')
for i, (z, v, why, c) in enumerate(CASES):
    y = 90 + 66 * i
    text(X0 - 10, y + 4, z, "end", INK, ' font-weight="bold"')
    path(f"M{X0} {y}H{X1}", INK, 0.4)
    (circle(px(v), y, 7, c) if c == BLUE else square(px(v), y, c))
    text(px(v) + (12 if v < 0.5 else -12), y - 7, f"{v:.1f}" if i < 3 else f"\u2212{-v:.2f}", "start" if v < 0.5 else "end")
    text(X0 + 4, y + 21, why, "start", c, ' font-size="11"')
text(px(TOTAL), 380, "dashed: true total effect 0.3", "middle", GREEN)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
