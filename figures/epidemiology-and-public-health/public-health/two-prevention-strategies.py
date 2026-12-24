"""High-risk and population strategies for a normally distributed risk factor (invented data).

Risk doubles every 20 units and is 2 % at the mean. Top: distribution of people and of cases,
with the cut-off of the high-risk strategy. Bottom: cases avoided by each strategy.
Used by content/epidemiology-and-public-health/public-health/population-and-high-risk-strategies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/public-health/two-prevention-strategies.py
"""
from math import erfc, exp, log, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
N, M, S, CUT, RM, DOUBLE = 100_000, 100, 15, 120, .02, 20
b = log(2) / DOUBLE
tail = lambda z: .5 * erfc(z / sqrt(2))
cases = N * RM * exp((b * S) ** 2 / 2)
mc = M + b * S * S                       # mean of the factor among cases
people_hi, cases_hi = tail((CUT - M) / S), tail((CUT - mc) / S)
SHIFT, DROP = 5, 20
av_high = cases * cases_hi * (1 - exp(-b * DROP))
av_pop = cases * (1 - exp(-b * SHIFT))
print(cases, mc, people_hi, cases_hi, av_high, av_pop, N * people_hi / av_high, N / av_pop)

W, H = 680, 480
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<path d="M0 0V6" stroke="{RED}" stroke-width="3"/></pattern></defs>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


X = lambda v: round(40 + 6 * (v - 50))
BASE = 270
pdf = lambda v, m: exp(-((v - m) / S) ** 2 / 2) / S / sqrt(2 * pi)
Y = lambda d: round(BASE - 7800 * d)
curve = lambda m, a=50, z=155: "L".join(f"{X(v)} {Y(pdf(v, m))}" for v in range(a, z + 1, 2))
text(20, 20, "Where the people are and where the cases come from", extra=' font-weight="bold"')
o.append(f'<path d="M{X(CUT)} {BASE}L{curve(mc, CUT, 154)}V{BASE}Z" fill="url(#h)"/>')
o.append(f'<path d="M{curve(M)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
o.append(f'<path d="M{curve(mc)}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append(f'<path d="M{X(50)} {BASE}H{X(155)}" stroke="{INK}"/>')
o.append(f'<path d="M{X(CUT)} {BASE}V62" stroke="{INK}" stroke-width="2" stroke-dasharray="3 3"/>')
for v in range(60, 151, 10):
    o.append(f'<path d="M{X(v)} {BASE}v5" stroke="{INK}"/>')
    text(X(v), BASE + 19, v, "middle")
text(X(100), BASE + 38, "risk factor (arbitrary units)", "middle")
text(X(86), 100, "people", "end", BLUE)
text(X(86), 116, "(solid)", "end", BLUE)
text(X(98), 200, "cases (dashed)", "middle", RED)
text(X(CUT) + 8, 72, f"above the cut-off of {CUT}:")
text(X(CUT) + 8, 90, f"{100 * people_hi:.0f} % of the people", c=BLUE)
text(X(CUT) + 8, 108, f"{100 * cases_hi:.0f} % of the cases (hatched)", c=RED)

text(20, 340, f"Cases avoided among {round(cases)} expected in ten years", extra=' font-weight="bold"')
for y, name, sub, n, treated, c in (
        (356, "High-risk", f"{DROP} units lower above {CUT}", av_high, N * people_hi, OCHRE),
        (404, "Population", f"{SHIFT} units lower for all", av_pop, N, GREEN)):
    text(20, y + 14, name)
    text(20, y + 30, sub)
    w = round(.8 * n)
    o.append(f'<rect x="200" y="{y}" width="{w}" height="32" fill="{c}" stroke="{INK}"/>')
    text(200 + w + 8, y + 14, f"{n:.0f} ({100 * n / cases:.0f} %)")
    text(200 + w + 8, y + 30, f"1 for every {treated / n:.0f} people")
text(20, 464, "Invented data: 100 000 people, risk 2 % at 100 units, doubling every 20 units.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
