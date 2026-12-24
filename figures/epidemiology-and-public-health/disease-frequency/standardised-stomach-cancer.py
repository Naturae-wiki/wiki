"""Crude and age-standardised incidence of stomach cancer in men, Cali and North Rhine-Westphalia.

Cases and person-years 2013-2017 from Table 1 of Gianicolo, Blettner and Stang, Eur J Epidemiol 2026
(doi 10.1007/s10654-025-01349-z, CC BY 4.0). Left: age-specific rates (log scale). Middle: share of
person-years by age. Right: overall rate with four sets of weights.
Used by content/epidemiology-and-public-health/disease-frequency/age-standardisation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/disease-frequency/standardised-stomach-cancer.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
AGES = ["0–19", "20–39", "40–59", "60–79", "80+"]
CALI = [(0, 1879110), (74, 1886884), (351, 1305887), (585, 523822), (206, 68998)]
NRW = [(2, 8630574), (133, 10853391), (1972, 13425892), (5505, 8725513), (2343, 1808240)]
rate = lambda t: [d / n * 1e5 for d, n in t]
py_ = lambda t: [n for _, n in t]
share = lambda w: [x / sum(w) for x in w]
std = lambda r, w: sum(a * b for a, b in zip(r, w)) / sum(w)
RC, RN, NC, NN = rate(CALI), rate(NRW), py_(CALI), py_(NRW)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=1.3, dash=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def dot(x, y, cali):
    if cali:
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{RED}"/>')
    else:
        o.append(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{BLUE}"/>')


BOLD = ' font-weight="bold"'
Y0, Y1 = 270, 70
dot(208, 20, True)
text(219, 24, "Cali, Colombia", c=RED)
dot(345, 20, False)
text(356, 24, "North Rhine-Westphalia", c=BLUE)

X0 = 46
gx = lambda i: X0 + 12 + 40 * i
ly = lambda r: round(Y0 - log10(r) / 3 * (Y0 - Y1))
text(140, 52, "Rate at each age", "middle", extra=BOLD)
path(f"M{X0} {Y1}V{Y0}H{X0 + 185}")
for v in (1, 10, 100, 1000):
    path(f"M{X0 - 4} {ly(v)}h4")
    text(X0 - 7, ly(v) + 4, v, "end")
for t, c, d in ((RC, RED, ""), (RN, BLUE, "6 4")):
    path("M" + "L".join(f"{gx(i)} {ly(t[i])}" for i in range(1, 5)), c, 2, d)
    for i in range(1, 5):
        dot(gx(i), ly(t[i]), t is RC)
for i in range(5):
    text(gx(i), Y0 + 17, AGES[i], "middle", extra=' font-size="11"')
text(140, Y0 + 38, "age / years", "middle")
text(gx(0) - 6, ly(2.2), "0–19:", extra=' font-size="11"')
text(gx(0) - 6, ly(2.2) + 13, "near 0", extra=' font-size="11"')

A = 290
text(A + 55, 52, "Person-years, %", "middle", extra=BOLD)
for k, (w, c, name) in enumerate(((share(NC), RED, "Cali"), (share(NN), BLUE, "NRW"))):
    y = Y0
    x = A + 62 * k
    for i, s in enumerate(w):
        h = round(s * (Y0 - Y1))
        y -= h
        o.append(f'<rect x="{x}" y="{y}" width="44" height="{h}" fill="{c}" '
                 f'fill-opacity="{0.08 + 0.17 * i:.2f}" stroke="{INK}"/>')
        if h > 13:
            text(x + 22, y + h // 2 + 4, round(100 * s), "middle", "white" if i > 3 else INK)
        if k == 1:
            text(x + 50, y + h // 2 + 4, AGES[i], extra=' font-size="11"')
    text(x + 22, Y0 + 17, name, "middle", c)

B0, B1 = 520, 665
bx = lambda v: round(B0 + v / 58 * (B1 - B0))
text(575, 52, "Overall rate", "middle", extra=BOLD)
path(f"M{B0} {Y1}V{Y0}H{B1}")
for v in (0, 20, 40):
    path(f"M{bx(v)} {Y0}v4")
    text(bx(v), Y0 + 17, v, "middle")
both = [a + b for a, b in zip(NC, NN)]
for k, (lab, a, b) in enumerate((("crude", std(RC, NC), std(RN, NN)), ("weights: Cali", std(RC, NC), std(RN, NC)),
                                 ("weights: NRW", std(RC, NN), std(RN, NN)),
                                 ("weights: both", std(RC, both), std(RN, both)))):
    y = 100 + 48 * k
    text(B0 + 6, y - 11, lab, extra=' font-size="11"')
    path(f"M{bx(min(a, b))} {y}H{bx(max(a, b))}", INK, 1)
    dot(bx(b), y, False)
    dot(bx(a), y, True)
    lo, hi = sorted(((a, RED), (b, BLUE)))
    if lo[0] < 15:                                  # too close to the axis: label below the marker
        text(bx(lo[0]), y + 19, f"{lo[0]:.1f}", "middle", lo[1], ' font-size="11"')
    else:
        text(bx(lo[0]) - 9, y + 4, f"{lo[0]:.1f}", "end", lo[1], ' font-size="11"')
    text(bx(hi[0]) + 9, y + 4, f"{hi[0]:.1f}", "start", hi[1], ' font-size="11"')
text(340, 338, "rates are new cases per 100 000 person-years, men, 2013–2017", "middle", extra=' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
