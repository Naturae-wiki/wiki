"""Olbers' paradox: the shell argument and the fraction of the sky covered by stellar discs.

Left: two shells of equal thickness around the observer. The shell at twice the radius holds
four times as many stars, each delivering a quarter of the flux, so both shells send the
observer the same light. Right: fraction of the sky covered by stars out to distance r,
f = 1 - exp(-r / lambda), with lambda = 1 / (n sigma) the mean free path of a line of sight
(n: number density of stars, sigma = pi R^2: cross-section of one star). The vertical line marks
r = c t0, the distance light covers in the age of the universe, for Sun-like stars at
n = 10^9 per cubic megaparsec.
Used by content/cosmology/homogeneous-universe/olbers-paradox.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/olbers-sky-coverage.py
"""
from math import cos, expm1, log10, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330

# --- Physics ---
C = 2.998e8                 # speed of light, m/s
YEAR = 3.156e7              # s
MPC = 3.086e22              # m
R_SUN = 6.957e8             # m
T0 = 13.8e9 * YEAR          # age of the universe, s
N_STARS = 1e9 / MPC ** 3    # stars per m^3 (illustrative round value)
LAMBDA = 1 / (N_STARS * pi * R_SUN ** 2)   # mean free path of a line of sight, m
X_NOW = C * T0 / LAMBDA     # c t0 in units of lambda


def covered(x):
    """Fraction of the sky covered by stars within x = r / lambda."""
    return -expm1(-x)


# --- Left panel: two shells ---
CX, CY, R1, DR = 150, 170, 55, 16
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
for r, dash in ((R1, ""), (2 * R1, ' stroke-dasharray="6 3"')):
    for rr in (r - DR // 2, r + DR // 2):
        out.append(f'<circle cx="{CX}" cy="{CY}" r="{rr}"{dash}/>')
out.append("</g>")
out.append(f'<rect x="{CX - 4}" y="{CY - 4}" width="8" height="8"/>')
for r, count, size, color in ((R1, 6, 5, RED), (2 * R1, 24, 2.5, BLUE)):
    for i in range(count):
        a = 2 * pi * (i + 0.5) / count
        out.append(f'<circle cx="{round(CX + r * cos(a))}" cy="{round(CY - r * sin(a))}" '
                   f'r="{size}" fill="{color}"/>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX}" y="{CY + 20}">observer</text>')
out.append(f'<text x="{CX}" y="18">radius 2r (dashed): 4N stars, flux F/4 each</text>')
out.append(f'<text x="{CX}" y="{H - 8}">radius r (solid): N stars, flux F each</text>')
out.append("</g>")

# --- Right panel: covered fraction, log-log ---
X0, X1, Y0, Y1 = 400, 640, 270, 30
LO, HI = -16, 2             # log10 of r / lambda
FLO, FHI = -16, 0           # log10 of covered fraction


def px(lx):
    return round(X0 + (lx - LO) / (HI - LO) * (X1 - X0))


def py(lf):
    return round(Y0 - (lf - FLO) / (FHI - FLO) * (Y0 - Y1))


def p10(e):
    return "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>')
ticks = "".join(f"M{px(e)} {Y0}v5" for e in range(LO, HI + 1, 4))
ticks += "".join(f"M{X0} {py(e)}h-5" for e in range(FLO, FHI + 1, 4))
out.append(f'<path d="{ticks}"/>')
pts = " ".join(f"{px(lx)},{py(log10(covered(10 ** lx)))}"
               for lx in (LO + i * (HI - LO) / 72 for i in range(73)))
out.append(f'<polyline points="{pts}" stroke-width="2"/>')
xn, yn = px(log10(X_NOW)), py(log10(covered(X_NOW)))
out.append(f'<path d="M{xn} {Y0}V{yn}H{X0}" stroke="{RED}" stroke-dasharray="5 3"/>')
out.append(f'<path d="M{px(0)} {Y0}V{py(log10(covered(1)))}" stroke="{BLUE}" '
           f'stroke-dasharray="2 3"/>')
out.append("</g>")
out.append(f'<circle cx="{xn}" cy="{yn}" r="5" fill="{RED}"/>')
out.append('<g text-anchor="middle">')
for e in range(LO, HI + 1, 4):
    out.append(f'<text x="{px(e)}" y="{Y0 + 20}">{p10(e)}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}">distance reached, r / λ</text>')
out.append(f'<text transform="translate(348 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'fraction of sky covered by stars</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for e in range(FLO, FHI + 1, 4):
    out.append(f'<text x="{X0 - 9}" y="{py(e) + 4}">{"1" if e == 0 else p10(e)}</text>')
out.append(f'<text x="{px(0) - 6}" y="{Y0 - 8}" fill="{BLUE}">r = λ</text>')
out.append("</g>")
mant, expo = f"{X_NOW:.1e}".split("e")
out.append(f'<text x="{xn + 10}" y="{yn + 4}" fill="{RED}">r = c t₀: {mant} × {p10(int(expo))}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
