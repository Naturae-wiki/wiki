"""The same constant rate ratio gives a risk ratio that shrinks towards 1 as follow-up lengthens.

Invented rates: 0.06 per person-year in the exposed and 0.02 in the unexposed, both constant, no
competing events. Left: risk 1 - exp(-rate * t) in each group. Right: rate ratio (constant, 3) and
ratio of the two risks.

Used by content/epidemiology-and-public-health/measures-of-association/risk-ratio-and-rate-ratio.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/measures-of-association/risk-ratio-over-time.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", fill=INK, extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>')


def path(d, stroke=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{dash}{extra}/>')


def line(points, stroke, dash="", width=2):
    path("M" + "L".join(f"{x} {y}" for x, y in points), stroke, width, dash)

RATE1, RATE0, T_MAX = 0.06, 0.02, 60
Y0, Y1 = 270, 60
LX0, LX1, RX0, RX1 = 66, 316, 410, 660


def risk(rate, t):
    return 1 - exp(-rate * t)


def tx(x0, x1, t):
    return round(x0 + t / T_MAX * (x1 - x0))


def ly(r):
    return round(Y0 - r * (Y0 - Y1))


def ry(r):
    return round(Y0 - r / 3.5 * (Y0 - Y1))


for x0, x1 in ((LX0, LX1), (RX0, RX1)):
    path(f"M{x0} {Y1}V{Y0}H{x1}" + "".join(f"M{tx(x0, x1, t)} {Y0}v4" for t in range(0, 61, 10)))
    for t in range(0, 61, 10):
        text(tx(x0, x1, t), Y0 + 18, t, "middle")
    text((x0 + x1) // 2, Y0 + 40, "years of follow-up", "middle")
for i in range(6):
    path(f"M{LX0 - 4} {ly(i / 5)}h4")
    text(LX0 - 8, ly(i / 5) + 4, f"{i / 5:.1f}", "end")
for i in range(4):
    path(f"M{RX0 - 4} {ry(i)}h4")
    text(RX0 - 8, ry(i) + 4, i, "end")
text(LX0 - 30, 30, "Risk of having become a case", extra=' font-weight="bold"')
text(RX0 - 30, 30, "Ratio, exposed to unexposed", extra=' font-weight="bold"')

ts = list(range(0, 61, 4))
line([(tx(LX0, LX1, t), ly(risk(RATE1, t))) for t in ts], RED)
line([(tx(LX0, LX1, t), ly(risk(RATE0, t))) for t in ts], BLUE, "7 4")
text(tx(LX0, LX1, 22), ly(risk(RATE1, 22)) - 12, "exposed", "end", RED)
text(tx(LX0, LX1, 40), ly(risk(RATE0, 40)) + 24, "unexposed", "start", BLUE)

line([(RX0, ry(3)), (RX1, ry(3))], GREEN, "2 3")
text(RX1, ry(3) - 8, "rate ratio = 3", "end", GREEN)
line([(tx(RX0, RX1, t), ry(risk(RATE1, t) / risk(RATE0, t))) for t in [0.01] + ts[1:]], OCHRE)
text(RX1, ry(1.72), "risk ratio", "end", OCHRE)
path(f"M{RX0} {ry(1)}H{RX1}", INK, 1, "7 4")
text(RX0 + 10, ry(1) + 17, "1 = no association")
for t in (1, 10, 20, 50):
    rr = risk(RATE1, t) / risk(RATE0, t)
    x, y = tx(RX0, RX1, t), ry(rr)
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{OCHRE}"/>')
    dx, dy = {1: (4, -14), 50: (-14, 20)}.get(t, (6, -8))
    text(x + dx, y + dy, f"{rr:.2f}")
    print(t, round(risk(RATE1, t), 4), round(risk(RATE0, t), 4), round(rr, 3))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
