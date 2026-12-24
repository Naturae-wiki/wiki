"""ROC curves: smooth curves of the two-normal model and the staircase from ten people.

Left: marker normal with SD 1 in both groups, means differing by d = 2 (the marker of the page on
sensitivity and specificity) or d = 1; dots at cut-offs 0.5, 1.0 and 1.5 for d = 2. Right: empirical
curve from five invented results with the condition and five without; its area is computed twice,
by trapezoids and by comparing all pairs.

Used by content/epidemiology-and-public-health/diagnostic-tests-and-screening/roc-curves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/diagnostic-tests-and-screening/roc-curve-and-staircase.py
"""
from math import sqrt
from statistics import NormalDist
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", fill=INK, extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>')


def path(d, stroke=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{dash}{extra}/>')


def line(points, stroke, dash="", width=2):
    path("M" + "L".join(f"{x} {y}" for x, y in points), stroke, width, dash)

Z = NormalDist()
Y0, Y1 = 290, 60
LX0, LX1, RX0, RX1 = 60, 290, 410, 640


def sx(x0, f):
    return round(x0 + f * 230)


def sy(s):
    return round(Y0 - s * (Y0 - Y1))


def frame(x0, title):
    path(f"M{x0} {Y1}V{Y0}H{x0 + 230}")
    path(f"M{x0} {Y0}L{x0 + 230} {Y1}", INK, 1, "2 3")
    for i in range(6):
        path(f"M{sx(x0, i / 5)} {Y0}v4M{x0 - 4} {sy(i / 5)}h4")
        text(sx(x0, i / 5), Y0 + 18, f"{i / 5:.1f}", "middle")
        text(x0 - 8, sy(i / 5) + 4, f"{i / 5:.1f}", "end")
    text(x0 + 115, Y0 + 40, "false positive rate, 1 − Sp", "middle")
    text(0, 0, "sensitivity, Se", "middle", INK, f' transform="translate({x0 - 38} 175) rotate(-90)"')
    text(x0 - 40, 26, title, extra=' font-weight="bold"')


frame(LX0, "Normal markers")
for d, col, dash in ((2, RED, ""), (1, BLUE, "7 4")):
    pts = []
    for i in range(61):
        c = -3.4 + i * (6.8 + d) / 60
        pts.append((sx(LX0, 1 - Z.cdf(c)), sy(1 - Z.cdf(c - d))))
    line([(LX0 + 230, Y1)] + pts + [(LX0, Y0)], col, dash)
    print("d", d, "AUC", round(Z.cdf(d / sqrt(2)), 4))
for c in (0.5, 1.0, 1.5):
    x, y = sx(LX0, 1 - Z.cdf(c)), sy(1 - Z.cdf(c - 2))
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>')
    text(x + 8, y + 15, "c = 0.5" if c == 0.5 else c, extra=' font-size="11"')
text(LX0 + 112, sy(0.29), f"solid: AUC = {Z.cdf(2 / sqrt(2)):.2f}", fill=RED, extra=' font-size="11"')
text(LX0 + 112, sy(0.21), f"dashed: AUC = {Z.cdf(1 / sqrt(2)):.2f}", fill=BLUE, extra=' font-size="11"')
text(LX0 + 112, sy(0.13), "dotted: AUC = 0.50", extra=' font-size="11"')

frame(RX0, "Ten people, every cut-off")
ILL, WELL = [3, 5, 6, 8, 9], [1, 2, 4, 5, 7]
pts = [(0.0, 0.0)] + [(sum(b >= c for b in WELL) / 5, sum(a >= c for a in ILL) / 5)
                      for c in sorted(set(ILL + WELL), reverse=True)]
poly = "M" + "L".join(f"{sx(RX0, f)} {sy(s)}" for f, s in pts)
out.append(f'<path d="{poly}V{Y0}Z" fill="{GREEN}" fill-opacity="0.15"/>')
path(poly, GREEN, 2)
for f, s in pts:
    out.append(f'<rect x="{sx(RX0, f) - 3}" y="{sy(s) - 3}" width="7" height="7" fill="{GREEN}"/>')
area = sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))
wins = sum((a > b) + 0.5 * (a == b) for a in ILL for b in WELL)
print("trapezoids", area, "pairs", wins, "/ 25 =", wins / 25)
text(RX0 + 108, sy(0.29), f"shaded area = {area:.2f}", fill=GREEN)
text(RX0 + 108, sy(0.21), f"= {wins} pairs / 25", fill=GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
