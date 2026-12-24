"""Thermal freeze-out of a heavy particle: abundance against temperature.

The comoving abundance Y = n / s (number density over entropy density) of a particle of mass
M_CHI is followed as the universe cools, x = m / T growing to the right. The script integrates

    dY/dx = -(lambda / x^2) (Y^2 - Y_eq^2),   lambda = s(T = m) <sigma v> / H(T = m),

with the non-relativistic equilibrium abundance Y_eq = 0.145 (g / g_*) x^(3/2) exp(-x), for three
annihilation cross-sections. While annihilations are fast, Y follows Y_eq (dashed); when they
become slower than the expansion, Y levels off. The horizontal line is the abundance that gives
the observed dark matter density, Omega h^2 = 0.120. Natural units (hbar = c = k_B = 1).
Used by content/particle-physics/beyond-the-standard-model/dark-matter.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/beyond-the-standard-model/wimp-freeze-out.py
"""
from math import exp, log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330

M_PL = 1.2209e19          # GeV, Planck mass
HBARC = 1.97327e-14       # GeV cm
C_CM = 2.99792458e10      # cm/s
M_CHI = 100.0             # GeV
G_CHI, G_STAR = 2.0, 90.0  # spin states of the particle; relativistic degrees of freedom
S0 = 2890.0               # cm^-3, entropy density today (T = 2.725 K)
RHO_C = 1.054e-5          # GeV cm^-3, critical density divided by h^2
OMEGA_OBS = 0.120         # observed cold dark matter density, Omega_c h^2
# cross-section <sigma v> in cm^3/s, colour, dash pattern
CASES = [(3e-27, BLUE, "9 3 2 3"), (3e-26, RED, ""), (3e-25, GREEN, "2 4")]


def lam(sv_cm3s):
    sv = sv_cm3s / (HBARC ** 2 * C_CM)                 # GeV^-2
    s_m = (2 * pi ** 2 / 45) * G_STAR * M_CHI ** 3     # entropy density at T = m
    h_m = 1.66 * sqrt(G_STAR) * M_CHI ** 2 / M_PL      # Hubble rate at T = m
    return s_m * sv / h_m


def y_eq(x):
    return 0.145 * (G_CHI / G_STAR) * x ** 1.5 * exp(-x)


def solve(sv, x0=1.0, x1=1000.0, n=6000):
    """Implicit Euler in ln x (the equation is stiff while Y tracks Y_eq)."""
    lm, y, pts = lam(sv), y_eq(x0), []
    dl = log(x1 / x0) / n
    for i in range(n + 1):
        x = x0 * exp(i * dl)
        if i:
            a = dl * x * lm / x ** 2                   # dx = x dln x
            y = (-1 + sqrt(1 + 4 * a * (y + a * y_eq(x) ** 2))) / (2 * a)
        if i % 60 == 0:
            pts.append((x, y))
    return pts


X0, X1, Y0, Y1 = 70, 500, 280, 24
LX0, LX1, LY0, LY1 = 0.0, 3.0, -14.0, -2.0            # log10 ranges of x and Y


def px(x):
    return X0 + (log10(x) - LX0) / (LX1 - LX0) * (X1 - X0)


def py(y):
    return Y0 - (max(log10(y), LY0) - LY0) / (LY1 - LY0) * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
t = "".join(f"M{px(10 ** k):.0f} {Y0}v4" for k in range(4))
t += "".join(f"M{X0} {py(10.0 ** k):.0f}h-4" for k in range(-14, -1, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}"/>')
# equilibrium curve
eq = [(10 ** (i / 40), y_eq(10 ** (i / 40))) for i in range(0, 121)]
eq = [(x, y) for x, y in eq if y > 10 ** LY0]
out.append('<polyline points="' + " ".join(f"{px(x):.0f},{py(y):.0f}" for x, y in eq) +
           '" stroke-dasharray="6 4"/>')
# observed abundance
y_obs = OMEGA_OBS * RHO_C / (M_CHI * S0)
out.append(f'<path d="M{X0} {py(y_obs):.0f}H{X1}" stroke="{OCHRE}" stroke-width="5" '
           f'stroke-opacity="0.45"/>')
results = []
for sv, color, dashes in CASES:
    pts = solve(sv)
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append('<polyline points="' + " ".join(f"{px(x):.0f},{py(y):.0f}" for x, y in pts) +
               f'" stroke="{color}" stroke-width="2"{style}/>')
    results.append((sv, color, pts[-1][1], M_CHI * pts[-1][1] * S0 / RHO_C))
out.append("</g>")

out.append('<g text-anchor="middle">')
for k in range(4):
    out.append(f'<text x="{px(10 ** k):.0f}" y="{Y0 + 18}">{10 ** k}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}">x = m / T  (time runs to the right)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'abundance Y = n / s</text>')
out.append("</g>")
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append('<g text-anchor="end">')
for k in range(-14, -1, 2):
    out.append(f'<text x="{X0 - 7}" y="{py(10.0 ** k) + 4:.0f}">10{str(k).translate(SUP)}</text>')
out.append("</g>")
out.append(f'<text x="{px(38):.0f}" y="{py(1e-13):.0f}">equilibrium (dashed)</text>')
y_top = py(max(r[2] for r in results))
out.append(f'<text x="{X1 + 8}" y="{y_top - 36:.0f}">final Ω h²</text>')
out.append(f'<text x="{X1 + 8}" y="{y_top - 20:.0f}">(σv in cm³/s)</text>')
for sv, color, y_inf, om in results:
    k = int(round(log10(sv / 3)))
    out.append(f'<text x="{X1 + 8}" y="{py(y_inf) + 4:.0f}" fill="{color}">'
               f'{om:.2g}  (σv = 3×10{str(k).translate(SUP)})</text>')
out.append(f'<text x="{px(1.3):.0f}" y="{py(y_obs) + 18:.0f}" fill="{OCHRE}">observed: Ω h² = 0.120</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    for sv, _, y_inf, om in results:
        print(f"sigma v = {sv:g} cm^3/s: Y = {y_inf:.3g}, Omega h^2 = {om:.3g}")
