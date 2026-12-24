"""Raman scattering by nitrogen: energy diagram and rotational Raman spectrum at 300 K.

Left: Rayleigh, Stokes and anti-Stokes scattering between the levels v = 0 and v = 1; the dashed
line is not an energy level (not to scale). Right: rotational Raman lines of 14N2 at 300 K from
its rotational constant, with intensities proportional to population times the rotational factor
(J+1)(J+2)/(2J+3) or J(J-1)/(2J-1), including the 2:1 weights of even and odd J.
Used by content/atomic-molecular-optical-physics/molecules/raman-scattering.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/n2-raman-spectrum.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"   # as in figures/naturae.py
W, H = 720, 340
B, KT = 1.98958, 208.510                            # rotational constant and k_B T / hc, 1/cm


def pop(j):
    """Population of one of the 2J+1 states of level J, up to a common factor."""
    return (1 if j % 2 else 2) * exp(-B * j * (j + 1) / KT)


stokes = {j: (B * (4 * j + 6), pop(j) * (j + 1) * (j + 2) / (2 * j + 3)) for j in range(21)}
anti = {j: (-B * (4 * j - 2), pop(j) * j * (j - 1) / (2 * j - 1)) for j in range(2, 23)}
top = max(s for _, s in stokes.values())


def px(w):
    return 530 - w / 180 * 180


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
Y0, Y1, YV = 280, 236, 90
out.append(f'<path d="M30 {Y0}H280M30 {Y1}H280" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M40 {YV}H190M205 {YV - 44}H280" stroke="{INK}" stroke-dasharray="4 4"/>'
           f'<text x="286" y="{Y0 + 4}">v = 0</text><text x="286" y="{Y1 + 4}">v = 1</text>')


def arrow(x, a, b, col, dash=""):
    s = 1 if b > a else -1
    return (f'<path d="M{x} {a}V{b - 7 * s}" stroke="{col}" stroke-width="2"{dash}/>'
            f'<path d="M{x - 4} {b - 8 * s}h8l-4 {8 * s}z" fill="{col}"/>')


for x, a, v, b, col, dash, lab in ((60, Y0, YV, Y0, INK, "", "Rayleigh"), (143, Y0, YV, Y1, RED, "", "Stokes"),
                                   (232, Y1, YV - 44, Y0, BLUE, "", "anti-Stokes")):
    out.append(arrow(x, a, v, INK) + arrow(x + 24, v, b, col, ' stroke-dasharray="7 3"' if col != INK else "")
               + f'<text x="{x + 12}" y="306" text-anchor="middle" fill="{col}">{lab}</text>')
out.append('<text x="40" y="82" font-size="11">no real level here</text>')

out.append(f'<path d="M350 280H710' + "".join(f"M{px(w):.0f} 280v4" for w in range(-150, 151, 50)) + f'" stroke="{INK}"/>')
for lines, col, dash in ((stokes, RED, ""), (anti, BLUE, ' stroke-dasharray="4 2"')):
    d = "".join(f"M{px(w):.1f} 280V{280 - 190 * s / top:.1f}" for w, s in lines.values() if s and abs(w) < 178)
    out.append(f'<path d="{d}" stroke="{col}" stroke-width="2"{dash}/>')
out.append(f'<path d="M530 280V40" stroke="{INK}" stroke-width="3"/>'
           '<rect x="478" y="20" width="104" height="16" fill="white"/>')
out.append('<g text-anchor="middle">' + "".join(
    f'<text x="{px(w):.0f}" y="298">{str(-w).replace("-", "−") if w else 0}</text>' for w in range(-150, 151, 50))
    + '<text x="530" y="32">Rayleigh (not to scale)</text>'
    f'<text x="430" y="72" fill="{RED}">Stokes</text><text x="625" y="72" fill="{BLUE}">anti-Stokes</text>'
    '<text x="530" y="322">change of wavenumber of the light (cm⁻¹)</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(sorted(stokes.items(), key=lambda t: -t[1][1])[:3], anti[8][1] / top)
