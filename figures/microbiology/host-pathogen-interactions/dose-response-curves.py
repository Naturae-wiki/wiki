"""Exponential dose-response model, P(d) = 1 - exp(-r d) with r = ln 2 / ID50, for two illustrative
pathogens: ID50 = 100 organisms (a low-dose pathogen, in the range quoted for Shigella) and
ID50 = 1e8 organisms (a high-dose pathogen, of the order quoted for Vibrio cholerae).
Used by content/microbiology/host-pathogen-interactions/colonisation-infection-and-disease.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/host-pathogen-interactions/dose-response-curves.py
"""
from math import exp, log, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 640, 330
X0, X1, Y0, Y1 = 70, 610, 270, 30        # plot area in pixels
LMIN, LMAX = 0, 11                        # log10 of the dose range shown
CURVES = [(100, RED, "", "ID₅₀ = 100 organisms"), (1e8, BLUE, "7 4", "ID₅₀ = 10⁸ organisms")]
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def p_inf(d, id50):
    return 1 - exp(-log(2) / id50 * d)


def px(logd):
    return round(X0 + (logd - LMIN) / (LMAX - LMIN) * (X1 - X0))


def py(p):
    return round(Y0 - p * (Y0 - Y1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>']
ticks = "".join(f"M{px(k)} {Y0}v5" for k in range(LMIN, LMAX + 1))
ticks += "".join(f"M{X0} {py(p / 4)}h-5" for p in range(5))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{X0} {py(0.5)}H{X1}" stroke-dasharray="3 3" stroke-width="1"/>')
for id50, color, dash, _ in CURVES:
    pts = " ".join(f"{px(k / 20)},{py(p_inf(10 ** (k / 20), id50))}" for k in range(LMIN * 20, LMAX * 20 + 1))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2.5"{style}/>')
out.append("</g>")
for id50, color, _, _ in CURVES:
    out.append(f'<circle cx="{px(log10(id50))}" cy="{py(0.5)}" r="5" fill="#ffffff" stroke="{color}" stroke-width="2"/>')

out.append('<g text-anchor="middle">')
for k in range(LMIN, LMAX + 1):
    out.append(f'<text x="{px(k)}" y="{Y0 + 19}">10{str(k).translate(SUP)}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 44}">dose, mean number of organisms (logarithmic scale)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">probability of infection</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for p in range(5):
    out.append(f'<text x="{X0 - 9}" y="{py(p / 4) + 4}">{p / 4:g}</text>')
out.append("</g>")
# Legend, in the empty middle of the plot.
for i, (_, color, dash, text) in enumerate(CURVES):
    y = 100 + 22 * i
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M262 {y}h34" stroke="{color}" stroke-width="2.5"{style}/>')
    out.append(f'<text x="304" y="{y + 4}">{text}</text>')
out.append(f'<text x="{X1 - 4}" y="{py(0.5) - 7}" text-anchor="end">50 %</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
