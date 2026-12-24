"""Absolute measures of effect: excess cases as an area, and the number needed to treat.

Left: invented population of 10 000, one quarter exposed, with risks 0.08 (exposed) and 0.02
(unexposed) over the same period. Width = people, height = risk, so area = cases.
Right: NNT = 1 / (R0 (1 - RR)) against the baseline risk R0 for RR = 0.75 (invented) and 0.5.
Used by content/epidemiology-and-public-health/measures-of-association/attributable-risk.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/measures-of-association/excess-cases-and-nnt.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
N, P, R1, R0 = 10000, 0.25, 0.08, 0.02
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">'
     f'<defs><pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<path d="M0 0V7" stroke="{RED}" stroke-width="2"/></pattern></defs>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=1.3, dash=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


BOLD = ' font-weight="bold"'
X0, X1, Y0, Y1 = 50, 320, 280, 50
px = lambda s: round(X0 + s * (X1 - X0))
py = lambda r: round(Y0 - r / 0.09 * (Y0 - Y1))
text(185, 26, "Area = number of cases", "middle", extra=BOLD)
for x, w, y, h, fill, op in ((X0, px(P) - X0, py(R0), Y0 - py(R0), BLUE, .3),
                             (px(P), X1 - px(P), py(R0), Y0 - py(R0), BLUE, .3),
                             (X0, px(P) - X0, py(R1), py(R0) - py(R1), "url(#h)", .8)):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" fill-opacity="{op}" stroke="{INK}"/>')
path(f"M{X0} {Y1}V{Y0}H{X1}")
for i in range(0, 9, 2):
    path(f"M{X0 - 4} {py(i / 100)}h4")
    text(X0 - 7, py(i / 100) + 4, f"{i} %", "end")
rp = P * R1 + (1 - P) * R0
path(f"M{px(P)} {py(rp)}H{X1}", GREEN, 2, "6 4")
text(X1, py(rp) - 7, f"risk of whole population {rp * 100:.1f} %", "end", GREEN)
base, exc = round(N * R0), round(N * P * (R1 - R0))
text(px(P) + 10, py(.062), f"excess: {exc} cases", c=RED)
text(px(P) + 10, py(.062) + 16, "in the exposed", c=RED)
path(f"M{px(P) + 7} {py(.062) - 4}H{px(P) - 14}", RED)
text(px(.62), py(.01) + 4, f"background: {base} cases", "middle", BLUE)
text(px(P / 2), Y0 + 18, "exposed", "middle")
text(px(P / 2), Y0 + 33, f"{round(N * P)}", "middle")
text(px((1 + P) / 2), Y0 + 18, "unexposed", "middle")
text(px((1 + P) / 2), Y0 + 33, f"{round(N * (1 - P))}", "middle")

A0, A1 = 405, 655                                  # log axes: R0 0.1 % to 100 %, NNT 1 to 10 000
qx = lambda r: round(A0 + (log10(r) + 3) / 3 * (A1 - A0))
qy = lambda n: round(Y0 - log10(n) / 4 * (Y0 - Y1))
text(530, 26, "Number needed to treat", "middle", extra=BOLD)
path(f"M{A0} {Y1}V{Y0}H{A1}")
for r, s in ((.001, "0.1 %"), (.01, "1 %"), (.1, "10 %"), (1, "100 %")):
    path(f"M{qx(r)} {Y0}v4")
    text(qx(r), Y0 + 18, s, "middle")
for n in (1, 10, 100, 1000, 10000):
    path(f"M{A0 - 4} {qy(n)}h4")
    text(A0 - 7, qy(n) + 4, n, "end")
text(530, Y0 + 38, "baseline risk without treatment", "middle")
nnt = lambda r, rr: 1 / (r * (1 - rr))
for rr, c, d in ((.75, RED, ""), (.5, BLUE, "7 4")):
    path(f"M{qx(.001)} {qy(nnt(.001, rr))}L{qx(1)} {qy(nnt(1, rr))}", c, 2.4, d)
for r in (.4, .1, .01):
    n = round(nnt(r, .75))
    o.append(f'<circle cx="{qx(r)}" cy="{qy(n)}" r="5" fill="{RED}"/>')
    text(qx(r) + 8, qy(n) - 6, n, c=RED)
text(qx(.0018), qy(6000), "RR 0.75 (solid)", c=RED)
text(qx(.0012), qy(130), "RR 0.5", c=BLUE)
text(qx(.0012), qy(130) + 15, "(dashed)", c=BLUE)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
