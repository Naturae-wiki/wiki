"""Nuclear density profiles, and the diffraction pattern they leave in electron scattering.

Left: the Fermi (Woods-Saxon) density profile rho(r)/rho_0 = 1 / (1 + exp((r - R)/a)) for three
nuclei, with R = 1.2 A^(1/3) fm and surface thickness a = 0.5 fm. The interior density is the
same for all of them; only the radius grows with A.
Right: |F(q)|^2 for a uniform sphere of radius R = 7.1 fm (lead-208 in this model), on a log
scale. The first minima sit at qR = 4.49 and 7.73; real nuclei, with a diffuse surface, fill the
minima in partly and fall off faster.
Used by content/nuclear-physics/nuclear-properties/nuclear-size.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/nuclear-properties/nuclear-density-and-form-factor.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 300
R0, A_SURF = 1.2, 0.5
# (label, mass number, colour, dash pattern) so the curves differ by more than colour.
NUCLEI = [("¹⁶O", 16, GREEN, "2 3"), ("⁴⁰Ca", 40, BLUE, "7 4"), ("²⁰⁸Pb", 208, RED, "")]
R_PB = 7.1
# Left frame (r from 0 to 10 fm, rho/rho0 from 0 to 1.1) and right frame (q from 0 to 1.6 /fm).
L = (60, 300, 250, 30)
RF = (400, 660, 250, 30)
LOG_MIN = -6
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def fermi(r, big_r):
    return 1.0 / (1.0 + math.exp((r - big_r) / A_SURF))


def form_factor_sq(q):
    x = q * R_PB
    if x < 1e-6:
        return 1.0
    f = 3 * (math.sin(x) - x * math.cos(x)) / x ** 3
    return f * f


def axes(svg, frame, xticks, yticks, xlabel, ylabel):
    x0, x1, y0, y1 = frame
    svg.append(f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>')
    for x, text in xticks:
        svg.append(f'<path d="M{x:.1f} {y0}v4" stroke="{INK}"/><text x="{x:.1f}" y="{y0 + 17}" '
                   f'text-anchor="middle" font-size="11">{text}</text>')
    for y, text in yticks:
        svg.append(f'<path d="M{x0} {y:.1f}h-4" stroke="{INK}"/><text x="{x0 - 7}" y="{y + 4:.1f}" '
                   f'text-anchor="end" font-size="11">{text}</text>')
    svg.append(f'<text x="{(x0 + x1) / 2}" y="{y0 + 34}" text-anchor="middle">{xlabel}</text>'
               f'<text transform="translate({x0 - 42} {(y0 + y1) / 2}) rotate(-90)" '
               f'text-anchor="middle">{ylabel}</text>')


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Left: density profiles.
    x0, x1, y0, y1 = L
    sx = lambda r: x0 + r / 10 * (x1 - x0)
    sy = lambda v: y0 - v / 1.1 * (y0 - y1)
    axes(svg, L, [(sx(r), str(r)) for r in range(0, 11, 2)],
         [(sy(v), f"{v:g}") for v in (0, 0.5, 1)], "r (fm)", "ρ / ρ₀")
    for k, (label, a_num, color, dash) in enumerate(NUCLEI):
        big_r = R0 * a_num ** (1 / 3)
        pts = " ".join(f"{sx(r):.1f},{sy(fermi(r, big_r)):.1f}" for r in [i * 0.2 for i in range(51)])
        da = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{da}/>')
        svg.append(f'<text x="{sx(big_r) + 4:.1f}" y="{sy(0.5) - 6 - 16 * k:.1f}" fill="{color}">'
                   f'{label}</text>')
    # Right: |F(q)|^2 on a log scale.
    x0, x1, y0, y1 = RF
    qx = lambda q: x0 + q / 1.6 * (x1 - x0)
    ly = lambda v: y1 + (0 - max(math.log10(max(v, 1e-12)), LOG_MIN)) / -LOG_MIN * (y0 - y1)
    axes(svg, RF, [(qx(q), f"{q:g}") for q in (0, 0.4, 0.8, 1.2, 1.6)],
         [(ly(10.0 ** e), "10" + str(e).translate(SUP) if e else "1") for e in (0, -2, -4, -6)], "q (1/fm)", "|F(q)|²")
    pts = " ".join(f"{qx(q):.1f},{ly(form_factor_sq(q)):.1f}" for q in sorted([i * 0.01 for i in range(161)] + [z / R_PB for z in (4.493, 7.725, 10.904)]))
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="1.8"/>')
    for xr in (4.49, 7.73):
        q = xr / R_PB
        svg.append(f'<text x="{qx(q) - 5:.1f}" y="{ly(1e-6) - 6:.1f}" text-anchor="end" font-size="10.5">'
                   f'qR = {xr}</text>')
    svg.append(f'<text x="{x1}" y="{y1 + 12}" text-anchor="end" font-size="11">uniform sphere, R = {R_PB} fm</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
