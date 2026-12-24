"""Same count, different denominator: the example of the scope-of-epidemiology page.

Forty cases in a village of 500 people and forty cases in a city of 5 million. Left: the counts,
which are equal. Right: the counts divided by the population, as cases per 100,000 people, on a
logarithmic scale; the script computes both rates and their ratio.
Used by content/epidemiology-and-public-health/disease-frequency/scope-of-epidemiology.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/disease-frequency/same-count-different-denominator.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 215
PER = 100_000
GROUPS = [("Village", 40, 500, RED), ("City", 40, 5_000_000, BLUE)]
rates = [c / n * PER for _, c, n, _ in GROUPS]
ratio = rates[0] / rates[1]

# Left panel: counts on a linear scale (0 to 50). Right panel: rates on a log scale.
LX0, LX1 = 130, 270
RX0, RX1, LOG_MIN, LOG_MAX = 350, 610, -1, 4
ROWS = (60, 120)


def lx(c):
    return round(LX0 + c / 50 * (LX1 - LX0))


def rx(r):
    return round(RX0 + (log10(r) - LOG_MIN) / (LOG_MAX - LOG_MIN) * (RX1 - RX0))


def num(v):
    return f"{v:,.0f}" if v >= 10 else f"{v:g}"


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<text x="{(LX0 + LX1) // 2}" y="24" text-anchor="middle" font-weight="bold">'
           f'Cases (count)</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="24" text-anchor="middle" font-weight="bold">'
           f'Cases per 100,000 people (log scale)</text>')
yb = ROWS[-1] + 40
for c in (0, 25, 50):
    out.append(f'<path d="M{lx(c)} 40V{yb}" stroke="{INK}" stroke-opacity="0.18"/>')
    out.append(f'<text x="{lx(c)}" y="{yb + 18}" text-anchor="middle">{c}</text>')
for lg in range(LOG_MIN, LOG_MAX + 1):
    out.append(f'<path d="M{rx(10 ** lg)} 40V{yb}" stroke="{INK}" stroke-opacity="0.18"/>')
    out.append(f'<text x="{rx(10 ** lg)}" y="{yb + 18}" text-anchor="middle">{num(10 ** lg)}</text>')
out.append(f'<path d="M{LX0} {yb}H{LX1}M{RX0} {yb}H{RX1}" stroke="{INK}"/>')
for (name, c, n, col), r, y in zip(GROUPS, rates, ROWS):
    hatch = "" if name == "Village" else ' stroke-dasharray="6 3"'
    out.append(f'<text x="{LX0 - 8}" y="{y + 10}" text-anchor="end" font-weight="bold">{name}</text>')
    out.append(f'<text x="{LX0 - 8}" y="{y + 26}" text-anchor="end" font-size="11">'
               f'pop. {n:,}</text>')
    out.append(f'<rect x="{LX0}" y="{y}" width="{lx(c) - LX0}" height="22" fill="{col}" '
               f'fill-opacity="0.85" stroke="{INK}"{hatch}/>')
    out.append(f'<text x="{lx(c) + 6}" y="{y + 16}">{c}</text>')
    out.append(f'<rect x="{RX0}" y="{y}" width="{rx(r) - RX0}" height="22" fill="{col}" '
               f'fill-opacity="0.85" stroke="{INK}"{hatch}/>')
    out.append(f'<text x="{rx(r) + 6}" y="{y + 16}">{num(r)}</text>')
out.append(f'<text x="{W // 2}" y="{H - 8}" text-anchor="middle">same count, but the village '
           f'rate is {ratio:,.0f} times the city rate</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
