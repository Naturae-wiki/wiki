"""Rotating phasors and the voltages they stand for.

Left: the phasors 3 V (resistor) and 4i V (coil) and their sum, turned by omega t = 25 degrees in
the complex plane. The plane is drawn with the real axis upwards, so that the real part of each
arrow is its height. Right: the three voltages against time; the height of each tip on the left is
the voltage at the marked moment.
Used by content/electromagnetism/circuits/phasors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/rotating-phasors.py
"""
from cmath import exp, phase
from math import pi, radians
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 720, 335
CX, CY, U = 165, 165, 25               # origin of the plane, pixels per volt
X0, X1 = 370, 700                      # time plot: phase omega t from 0 to 2 pi
NOW = radians(25)
PH = [("V", 3 + 4j, INK, "", 2.8), ("coil", 4j, BLUE, "7 4", 2.2), ("resistor", 3 + 0j, RED, "2 3", 2.6)]
assert abs(sum(p for _, p, *_ in PH[1:]) - PH[0][1]) < 1e-12


def xy(z):
    """Complex number -> pixel, with the real axis upwards and the imaginary axis to the left."""
    return CX - U * z.imag, CY - U * z.real


def arrow(z0, z1, color, dash, width):
    (xa, ya), (xb, yb) = xy(z0), xy(z1)
    n = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    ux, uy = (xb - xa) / n, (yb - ya) / n
    bx, by = xb - 11 * ux, yb - 11 * uy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{xa:.1f} {ya:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{xb:.1f},{yb:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
            f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="{color}"/>')


rot = exp(1j * NOW)
xn = X0 + (X1 - X0) * NOW / (2 * pi)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<circle cx="{CX}" cy="{CY}" r="{5 * U}" fill="none" stroke="{INK}" stroke-opacity=".35"/>')
out.append(f'<path d="M{CX} {CY + 135}V{CY - 140}M{CX + 135} {CY}H{CX - 140}" stroke="{INK}" stroke-opacity=".6"/>')
out.append(f'<text x="{CX - 8}" y="{CY - 131}" text-anchor="end">real axis</text>')
out.append(f'<text x="2" y="{CY + 20}">imag.</text><text x="2" y="{CY + 36}">axis</text>')
# Projections to the time plot, then the phasors
for name, p, color, dash, width in PH:
    x, y = xy(p * rot)
    out.append(f'<path d="M{x:.1f} {y:.1f}H{xn:.1f}" stroke="{color}" stroke-opacity=".7" stroke-dasharray="1 4"/>')
for name, p, color, dash, width in PH:
    out.append(arrow(0, p * rot, color, dash, width))
out.append(arrow(3 * rot, (3 + 4j) * rot, BLUE, "7 4", 1.2))
r = 142
za, zb = (xy(r / U * exp(1j * radians(a))) for a in (308, 336))
out.append(f'<path d="M{za[0]:.1f} {za[1]:.1f}A{r} {r} 0 0 0 {zb[0]:.1f} {zb[1]:.1f}" fill="none" stroke="{INK}" '
           'stroke-width="1.6"/>')
t = 1j * exp(1j * radians(336))
tip = r / U * exp(1j * radians(336)) + 9 / U * t
base = r / U * exp(1j * radians(336))
side = 5 / U * exp(1j * radians(336))
out.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in (xy(tip), xy(base + side), xy(base - side)))
           + f'"/><text x="{CX + 100}" y="{CY - 118}">turns at ω</text>')
# Time plot
out.append(f'<path d="M{X0} {CY - 140}V{CY + 135}M{X0} {CY}H{X1}" stroke="{INK}"/>')
for v in (-5, 0, 5):
    out.append(f'<path d="M{X0} {CY - U * v}h-4" stroke="{INK}"/><text x="{X0 - 7}" y="{CY - U * v - 5}" '
               f'text-anchor="end">{str(v).replace("-", "−")} V</text>')
for name, p, color, dash, width in PH:
    pts = " ".join(f"{X0 + (X1 - X0) * i / 60:.1f},{CY - U * (p * exp(2j * pi * i / 60)).real:.1f}" for i in range(61))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')
    out.append(f'<circle cx="{xn:.1f}" cy="{CY - U * (p * rot).real:.1f}" r="4" fill="{color}"/>')
out.append(f'<text x="{X1}" y="{CY + 18}" text-anchor="end">time</text>')
for x, (name, p, color, dash, width) in zip((385, 485, 575), PH):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    label = "sum" if name == "V" else name
    out.append(f'<path d="M{x} 322h28" stroke="{color}" stroke-width="{width}"{d}/><text x="{x + 34}" y="327">{label}</text>')
out.append("</svg>")

if __name__ == "__main__":
    print("sum", abs(PH[0][1]), phase(PH[0][1]) * 180 / pi)
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
