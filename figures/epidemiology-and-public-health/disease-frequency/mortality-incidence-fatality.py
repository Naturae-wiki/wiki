"""Mortality as incidence times case fatality, and case fatality underestimated in a growing epidemic.

Left: log-log plane of incidence against case fatality; the lines join diseases with the same
cause-specific mortality (steady state, mortality = incidence x fatality). A and B are invented.
Right: invented epidemic doubling every 2 weeks, 2 percent of cases die, deaths are recorded
4 weeks after the case; cumulative cases and (deaths / 0.02), so that a gap shows the missing deaths.

Used by content/epidemiology-and-public-health/disease-frequency/mortality-and-case-fatality.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/disease-frequency/mortality-incidence-fatality.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", fill=INK, extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>')


def path(d, stroke=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{dash}{extra}/>')


def line(points, stroke, dash="", width=2):
    path("M" + "L".join(f"{x} {y}" for x, y in points), stroke, width, dash)

Y0, Y1 = 278, 62
LX0, LX1, RX0, RX1 = 74, 314, 420, 640


def lx(inc):          # incidence 1 to 10,000 per 100,000 per year
    return round(LX0 + log10(inc) / 4 * (LX1 - LX0))


def ly(cfr):          # case fatality 0.01 % to 100 %
    return round(Y0 - (log10(cfr) + 4) / 4 * (Y0 - Y1))


path(f"M{LX0} {Y1}V{Y0}H{LX1}")
for i, s in enumerate(("1", "10", "100", "1000", "10 000")):
    x = lx(10 ** i)
    path(f"M{x} {Y0}v4")
    text(x, Y0 + 18, s, "middle")
for i, s in enumerate(("0.01 %", "0.1 %", "1 %", "10 %", "100 %")):
    y = ly(10 ** (i - 4))
    path(f"M{LX0 - 4} {y}h4")
    text(LX0 - 7, y + 4, s, "end")
text((LX0 + LX1) // 2, Y0 + 38, "new cases per 100 000 per year", "middle")
text(14, 24, "Case fatality against incidence", extra=' font-weight="bold"')
text(14, 42, "dotted lines: equal mortality per 100 000 per year", extra=' font-size="11"')
for m in (1, 10, 100):
    # from fatality 1 (incidence m) down to incidence 10,000
    line([(lx(m), ly(1)), (lx(10000), ly(m / 10000))], INK, "2 3", 1)
    text(lx(3000) + 2, ly(m / 3000) - 9, m, "middle")
for name, inc, cfr, col, shape in (("A", 400, 0.025, RED, "c"), ("B", 20, 0.5, BLUE, "s")):
    x, y = lx(inc), ly(cfr)
    if shape == "c":
        out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
    else:
        out.append(f'<rect x="{x - 5}" y="{y - 5}" width="11" height="11" fill="{col}"/>')
    text(x - 10, y + 16, name, "end", col, ' font-weight="bold"')
    print(name, inc * cfr, "deaths per 100,000 per year")

CFR, DOUBLING, DELAY = 0.02, 2, 4          # weeks
N12 = 8000                                  # cumulative cases at week 12


def cases(w):
    return N12 * 2 ** ((w - 12) / DOUBLING)


def rx(w):
    return round(RX0 + w / 12 * (RX1 - RX0))


def ry(n):
    return round(Y0 - n / 8000 * (Y0 - Y1))


text(366, 24, "A growing epidemic, seen in week 12", extra=' font-weight="bold"')
path(f"M{RX0} {Y1}V{Y0}H{RX1}")
for w in range(0, 13, 2):
    path(f"M{rx(w)} {Y0}v4")
    text(rx(w), Y0 + 18, w, "middle")
for n in range(0, 8001, 2000):
    path(f"M{RX0 - 4} {ry(n)}h4")
    text(RX0 - 7, ry(n) + 4, n, "end")
text((RX0 + RX1) // 2, Y0 + 38, "week", "middle")
weeks = [i / 2 for i in range(25)]
line([(rx(w), ry(cases(w))) for w in weeks], RED)
line([(rx(w), ry(cases(w - DELAY))) for w in weeks], BLUE, "7 4")
text(rx(8.2), ry(4300), "cases so far", "end", RED)
text(rx(8.2), ry(4300) + 15, f"({cases(12):.0f})", "end", RED)
path(f"M{rx(12)} {ry(8000)}V{ry(2000)}", INK, 1, "2 3")
text(RX0 + 8, Y1 + 2, "blue, dashed: cases old enough", fill=BLUE)
text(RX0 + 8, Y1 + 17, "for their deaths to be", fill=BLUE)
text(RX0 + 8, Y1 + 32, f"recorded ({cases(8):.0f})", fill=BLUE)
d = CFR * cases(8)
print("deaths recorded", d, "naive", d / cases(12), "lag-adjusted", d / cases(8))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
