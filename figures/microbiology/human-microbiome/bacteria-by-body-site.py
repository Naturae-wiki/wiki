"""Number of bacteria at each body site, on a logarithmic scale.

Order-of-magnitude bounds from Table 1 of Sender, Fuchs and Milo, PLoS Biology 14:e1002533
(2016), drawn as horizontal bars, with the best estimate for the colon (0.92e11 bacteria per
gram of stool times 400 g of contents) marked on its bar. The script also prints the share of
all the bounds that the colon accounts for.
Used by content/microbiology/human-microbiome/human-microbiome.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/human-microbiome/bacteria-by-body-site.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
# (site, log10 of the upper bound on the number of bacteria)
SITES = [("Colon", 14), ("Dental plaque", 12), ("Ileum", 11), ("Saliva", 11), ("Skin", 11),
         ("Stomach", 7), ("Duodenum + jejunum", 7)]
COLON_BEST = 0.92e11 * 400          # bacteria per gram of stool x grams of colon contents
LOG_MIN, LOG_MAX = 6, 15
X0, X1, Y_TOP, ROW = 170, 620, 30, 30


def px(lg):
    """log10(count) -> pixel column."""
    return round(X0 + (lg - LOG_MIN) / (LOG_MAX - LOG_MIN) * (X1 - X0))


def sup(n):
    """Integer written with Unicode superscript digits."""
    return str(n).translate(str.maketrans("0123456789", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079"))


total = sum(10 ** lg for _, lg in SITES)
print(f"colon best estimate {COLON_BEST:.2e}; colon bound is {1e14 / total:.1%} of all bounds")

y_axis = Y_TOP + ROW * len(SITES) + 6
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Grid and axis: one line per factor of ten.
for lg in range(LOG_MIN, LOG_MAX + 1):
    x = px(lg)
    out.append(f'<path d="M{x} {Y_TOP - 6}V{y_axis}" stroke="{INK}" stroke-opacity="0.18"/>')
    out.append(f'<text x="{x}" y="{y_axis + 18}" text-anchor="middle">10{sup(lg)}</text>')
out.append(f'<path d="M{X0} {y_axis}H{X1}" stroke="{INK}"/>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{y_axis + 40}" text-anchor="middle">number of '
           f'bacteria (upper bound, logarithmic scale)</text>')
for i, (site, lg) in enumerate(SITES):
    y = Y_TOP + i * ROW
    fill = RED if site == "Colon" else (BLUE if lg >= 11 else GREEN)
    out.append(f'<rect x="{X0}" y="{y}" width="{px(lg) - X0}" height="20" fill="{fill}" '
               f'fill-opacity="0.85"/>')
    out.append(f'<text x="{X0 - 8}" y="{y + 15}" text-anchor="end">{site}</text>')
# Best estimate for the colon: a diamond with a label.
xb, yb = px(log10(COLON_BEST)), Y_TOP + 10
out.append(f'<path d="M{xb} {yb - 8}l7 8l-7 8l-7 -8z" fill="#ffffff" stroke="{INK}"/>')
out.append(f'<text x="{xb - 12}" y="{Y_TOP + 15}" text-anchor="end" fill="#ffffff">'
           f'best estimate {COLON_BEST / 1e13:.1f} \u00d7 10{sup(13)}</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
