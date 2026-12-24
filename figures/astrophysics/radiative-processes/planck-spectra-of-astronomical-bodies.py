"""Planck spectra B_nu(T) of five astronomical bodies on logarithmic axes.

Shows that the curves never cross, that all have the same shape, that their peaks lie on a line of
slope 3 (B at the peak grows as T^3), and where visible light falls on each curve.
Used by content/astrophysics/radiative-processes/blackbody-radiation-in-astrophysics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/radiative-processes/planck-spectra-of-astronomical-bodies.py
"""
from math import expm1, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H_P, C, K_B = 6.62607015e-34, 2.99792458e8, 1.380649e-23
W, H = 660, 420
X0, X1, Y0, Y1 = 70, 640, 362, 22          # pixel edges of the plot
LX, LY = (9, 19.5), (-21, 5)               # decades of frequency and of B_nu
X_PEAK = 2.821439
# temperature, colour, dash pattern, label
BODIES = [(2.725, INK, "", "sky, 2.725 K"), (255, GREEN, "8 4", "Earth, 255 K"),
          (5772, OCHRE, "", "Sun, 5772 K"), (3e4, BLUE, "3 3", "hot star, 30 000 K"),
          (1e6, RED, "10 3 2 3", "neutron star, 1 000 000 K")]


def planck(nu, t):
    return 2 * H_P * nu**3 / C**2 / expm1(H_P * nu / (K_B * t))


def px(lx):
    return X0 + (lx - LX[0]) / (LX[1] - LX[0]) * (X1 - X0)


def py(ly):
    return Y0 - (ly - LY[0]) / (LY[1] - LY[0]) * (Y0 - Y1)


def power(n):
    return "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
va, vb = (px(log10(C / lam)) for lam in (750e-9, 400e-9))
out.append(f'<rect x="{va:.1f}" y="{Y1}" width="{vb - va:.1f}" height="{Y0 - Y1}" fill="{OCHRE}" '
           f'fill-opacity="0.25"/>')
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}"/>')
out.append('<path d="' + "".join(f"M{px(n):.1f} {Y0}v5" for n in range(9, 20))
           + "".join(f"M{X0} {py(n):.1f}h-5" for n in range(-20, 5, 4)) + '"/>')
ends = [(log10(X_PEAK * K_B * t / H_P), log10(planck(X_PEAK * K_B * t / H_P, t))) for t in (2.725, 1e6)]
out.append(f'<path d="M{px(ends[0][0]):.1f} {py(ends[0][1]):.1f}L{px(ends[1][0]):.1f} '
           f'{py(ends[1][1]):.1f}" stroke-dasharray="1 4"/>')
labels = []
for i_body, (t, color, dash, name) in enumerate(reversed(BODIES)):
    pts = []
    for i in range(211):
        lx = LX[0] + i * 0.05
        if H_P * 10**lx / (K_B * t) > 300:
            break
        ly = log10(planck(10**lx, t))
        if ly >= LY[0]:
            pts.append(f"{px(lx):.0f},{py(ly):.1f}")
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(pts)}" stroke="{color}" stroke-width="2"{d}/>')
    nu = X_PEAK * K_B * t / H_P
    x, y = px(log10(nu)), py(log10(planck(nu, t)))
    labels.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
    row = 38 + 19 * i_body
    out.append(f'<path d="M86 {row}h44" stroke="{color}" stroke-width="2"{d}/>')
    labels.append(f'<text x="138" y="{row + 5}" fill="{color}">{name}</text>')
out.append("</g>")
out += labels
out.append(f'<text x="{(va + vb) / 2:.1f}" y="{Y1 - 7}" text-anchor="middle">visible light</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(n):.1f}" y="{Y0 + 21}">{power(n)}</text>' for n in range(9, 20)]
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 46}">frequency (Hz)</text>')
out.append(f'<text transform="translate(15 {(Y0 + Y1) / 2}) rotate(-90)">'
           'B(ν, T) in W per m² per sr per Hz</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{X0 - 8}" y="{py(n) + 5:.1f}">{power(n)}</text>' for n in range(-20, 5, 4)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
