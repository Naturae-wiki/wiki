"""Years of life lost and years lived with disability (all data invented).

Top: one person's life as an area of health against age. Bottom: three diseases in a
population of 100 000 in one year, ranked by deaths and by DALYs.
Used by content/epidemiology-and-public-health/public-health/burden-of-disease.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/public-health/dalys-lifeline-and-ranking.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
STD = {20: 66, 40: 47, 60: 28, 75: 15}   # invented standard remaining life expectancy
# name: deaths by age, prevalent cases, disability weight
DIS = {"A": ({40: 10, 75: 90}, 600, .3), "B": ({20: 25}, 500, .1), "C": ({}, 12_000, .2)}
W, H = 680, 500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<path d="M0 0V6" stroke="{OCHRE}" stroke-width="3"/></pattern></defs>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def rect(x, y, w, h, fill):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}"/>')


BOLD = ' font-weight="bold"'
ONSET, DEATH, WT = 40, 60, .3
END = DEATH + STD[DEATH]
X = lambda a: 80 + 6 * a
Y = lambda q: round(190 - 140 * q)
text(20, 20, "One life: health lost is an area", extra=BOLD)
rect(X(0), Y(1), 6 * ONSET, Y(0) - Y(1), "#dfe7d6")
rect(X(ONSET), Y(1 - WT), 6 * (DEATH - ONSET), Y(0) - Y(1 - WT), "#dfe7d6")
rect(X(ONSET), Y(1), 6 * (DEATH - ONSET), Y(1 - WT) - Y(1), "url(#h)")
rect(X(DEATH), Y(1), 6 * STD[DEATH], Y(0) - Y(1), RED)
for q in (0, 1 - WT, 1):
    text(72, Y(q) + 4, f"{q:g}", "end")
text(20, 125, "health", "middle", extra=' transform="rotate(-90 20 125)"')
for a in (0, 20, ONSET, DEATH, END):
    o.append(f'<path d="M{X(a)} 190v5" stroke="{INK}"/>')
    text(X(a), 209, a, "middle")
text(X(44), 226, "age (years)", "middle")
text(X(20), 125, "lived in full health", "middle")
text(X(50), 45, f"YLD = 20 × 0.3 = {20 * WT:g}", "middle")
text(X(DEATH) + 84, 116, "YLL = 28", "middle", "#fff", BOLD)
text(X(DEATH) + 84, 134, "years lost by death", "middle", "#fff")

text(20, 262, "Three diseases, 100 000 people, one year", extra=BOLD)
text(170, 284, "deaths")
text(300, 284, "DALYs = YLL (solid) + YLD (hatched)")
for i, (n, (d, prev, w)) in enumerate(DIS.items()):
    y = 296 + 58 * i
    deaths, yll, yld = sum(d.values()), sum(v * STD[a] for a, v in d.items()), prev * w
    print(n, deaths, yll, yld, yll + yld)
    text(20, y + 14, f"Disease {n}", extra=BOLD)
    text(20, y + 30, ("fatal, mostly late", "fatal, early", "common, not fatal")[i])
    if deaths:
        rect(170, y, deaths * 9 // 10, 32, INK)
    text(170 + deaths * 9 // 10 + 6, y + 20, deaths)
    a, b = round(yll / 9), round(yld / 9)
    if a:
        rect(300, y, a, 32, RED)
    rect(300 + a, y, b, 32, "url(#h)")
    text(300 + a + b + 8, y + 20, f"{yll + yld:.0f}")
text(20, 484, "All numbers are invented. By deaths the order is A, B, C; by DALYs it is C, A, B.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
pv = lambda e, r=.03: (1 - exp(-r * e)) / r
print(pv(66), pv(15), pv(66) / pv(15), 66 / 15, 12000 * (2 - exp(-1 / 15)), 1 - .8 * .7, 2630 / 1e5)
print(sum(25 * pv(66) for _ in "x") + 50, 10 * pv(47) + 90 * pv(15) + 180)
