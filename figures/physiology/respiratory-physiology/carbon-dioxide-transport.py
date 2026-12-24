"""Carbon dioxide in the red cell, and carbon dioxide curves with the Haldane effect.

Figure for physiology/respiratory-physiology/carbon-dioxide-transport.
Right panel: bicarbonate of whole blood at five CO2 pressures (model values, Bellelli
2026, Table 3, Hb 150 g/L), joined by power laws between neighbouring points, plus
dissolved gas 0.03 mmol/L per mmHg. Partly saturated blood is a weighted mean of the
two curves. Carbamate is left out. The script prints the numbers used in the page.
Run: python3 carbon-dioxide-transport.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 380
P = [10, 20, 40, 80]
OXY = [9.4, 13.4, 18.8, 25.6]
DEO = [11.7, 16.5, 22.7, 30.4]


def bic(p, tab):
    i = min(max(sum(p >= q for q in P) - 1, 0), 2)
    f = log(p / P[i]) / log(P[i + 1] / P[i])
    return exp(log(tab[i]) + f * (log(tab[i + 1]) - log(tab[i])))


def content(p, sat):
    return sat * bic(p, OXY) + (1 - sat) * bic(p, DEO) + 0.03 * p


def solve(c, sat):
    lo, hi = 20, 79
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if content(mid, sat) < c else (lo, mid)
    return lo


SA, SV = 0.972, 0.743
LOAD = 200 / 5 / 22.4
ca = content(40, SA)
pv, pno = solve(ca + LOAD, SV), solve(ca + LOAD, SA)
print(f"load {LOAD:.2f}  Ca {ca:.2f}  Cv {ca + LOAD:.2f}  Pv {pv:.1f}  without Haldane {pno:.1f}")
print(f"same PCO2 40, venous saturation: {content(40, SV):.2f}")

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')



def arrow(d, w=1.5):
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" marker-end="url(#a)"/>')


B = ' font-weight="bold"'
text(10, 18, "In a tissue capillary", "start", B)
text(10, 44, "tissue cell", "start")
out.append(f'<rect x="10" y="52" width="320" height="22" fill="{OCHRE}" fill-opacity="0.25" stroke="{OCHRE}"/>')
text(60, 68, "CO₂")
out.append(f'<rect x="10" y="74" width="320" height="292" fill="{OCHRE}" fill-opacity="0.07"/>')
text(18, 356, "plasma", "start")
out.append(f'<rect x="28" y="122" width="236" height="206" rx="40" fill="{RED}" fill-opacity="0.12" '
           f'stroke="{RED}" stroke-width="2"/>')
text(146, 344, "red blood cell", extra=f' fill="{RED}"')
arrow("M60 76V148")
arrow("M84 66C180 72 200 88 268 100")
text(276, 104, "dissolved", "start", ' font-size="11"')
text(60, 164, "CO₂")
text(60, 180, "+ H₂O")
arrow("M84 166H160")
text(124, 146, "carbonic", extra=' font-size="11"')
text(124, 158, "anhydrase", extra=' font-size="11"')
text(206, 170, "H⁺ + HCO₃⁻")
arrow("M226 178L262 212")
arrow("M262 214L296 226")
text(300, 244, "HCO₃⁻")
arrow("M296 268L212 258")
text(306, 284, "Cl⁻")
text(192, 262, "Cl⁻")
out.append(f'<ellipse cx="264" cy="238" rx="7" ry="30" fill="{BLUE}" fill-opacity="0.5" stroke="{BLUE}"/>')
text(326, 312, "exchanger", "end", f' fill="{BLUE}" font-size="11"')
arrow("M174 178C172 200 158 212 140 220")
out.append(f'<circle cx="104" cy="240" r="34" fill="{RED}" fill-opacity="0.35" stroke="{RED}"/>')
text(104, 238, "Hb")
text(104, 253, "binds H⁺", extra=' font-size="11"')
arrow("M72 186L86 208")
text(32, 204, "a little", "start", ' font-size="11"')
arrow("M104 274V296")
text(104, 312, "O₂ leaves")

X0, X1, Y0, Y1 = 396, 664, 34, 324
PA, PB, CA, CB = 30, 60, 16, 28


def X(p):
    return round(X0 + (X1 - X0) * (p - PA) / (PB - PA))


def Y(c):
    return round(Y1 - (Y1 - Y0) * (c - CA) / (CB - CA))


text(X0, 18, "Blood curves for carbon dioxide", "start", B)
out.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="none" stroke="{INK}"/>')
for p in range(30, 61, 10):
    out.append(f'<path d="M{X(p)} {Y1}v5" stroke="{INK}"/>')
    text(X(p), Y1 + 19, p)
for c in range(16, 29, 4):
    out.append(f'<path d="M{X0 - 5} {Y(c)}H{X0}" stroke="{INK}"/>')
    text(X0 - 9, Y(c) + 4, c, "end")
text((X0 + X1) // 2, Y1 + 38, "CO₂ pressure / mmHg")
out.append('<text x="360" y="179" text-anchor="middle" transform="rotate(-90 360 179)">'
           'bicarbonate + dissolved / mmol/L</text>')
for sat, col, dash in ((SA, RED, ""), (SV, BLUE, ' stroke-dasharray="8 4"')):
    pts = " ".join(f"{X(p)},{Y(content(p, sat))}" for p in range(30, 61, 2))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"{dash}/>')
cv = ca + LOAD
out.append(f'<path d="M{X(40)} {Y(ca)}L{X(pv)} {Y(cv)}" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M{X(pv)} {Y(cv)}H{X(pno)}V{Y1}M{X(pv)} {Y(cv)}V{Y1}M{X(40)} {Y(ca)}V{Y1}" '
           f'fill="none" stroke="{INK}" stroke-dasharray="3 3"/>')
for p, c, lab in ((40, ca, "a"), (pv, cv, "v"), (pno, cv, "x")):
    out.append(f'<circle cx="{X(p)}" cy="{Y(c)}" r="4.5" fill="{INK}"/>')
    text(X(p) + (-10 if lab == "v" else 10), Y(c) + (-8 if lab == "v" else 16), lab, extra=B)
text(X(45), 66, "74% saturated with O₂", extra=f' fill="{BLUE}"')
text(X(45), 81, "(venous), dashed", extra=f' fill="{BLUE}"')
text(X(59.6), 246, "97% saturated", "end", f' fill="{RED}"')
text(X(59.6), 261, "(arterial), solid", "end", f' fill="{RED}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
