"""Impedance of R, L, C and of their series combination, against frequency and in the complex plane.

Left: moduli for R = 20 ohm, L = 10 mH, C = 1 microfarad and for the three in series, on
logarithmic axes. Right: the series impedance R + i(omega L - 1/omega C) as an arrow at two
frequencies; as omega changes its tip moves along the vertical line Re Z = R.
Used by content/electromagnetism/circuits/impedance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/impedance-frequency-and-plane.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 345
R, L, C = 20.0, 10e-3, 1e-6
X0, X1, Y0, Y1 = 62, 400, 285, 30       # log-log plot
E0, E1, Z0, Z1 = 3.0, 5.0, 0.7, 3.2     # decades of omega and of |Z|


def series(w):
    return complex(R, w * L - 1 / (w * C))


def px(w):
    return X0 + (log10(w) - E0) / (E1 - E0) * (X1 - X0)


def py(z):
    return Y0 - (log10(z) - Z0) / (Z1 - Z0) * (Y0 - Y1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for e, s in ((3, "10³"), (4, "10⁴"), (5, "10⁵")):
    out.append(f'<path d="M{px(10 ** e):.1f} {Y0}v5" stroke="{INK}"/><text x="{px(10 ** e):.1f}" y="{Y0 + 21}" '
               f'text-anchor="middle">{s}</text>')
for z in (10, 100, 1000):
    out.append(f'<path d="M{X0} {py(z):.1f}h-5" stroke="{INK}"/><text x="{X0 - 9}" y="{py(z) + 5:.1f}" '
               f'text-anchor="end">{z}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 45}" text-anchor="middle">angular frequency, rad/s</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">|Z|, ohm</text>')


def straight(f, color, dash):
    return (f'<path d="M{px(1e3):.1f} {py(f(1e3)):.1f}L{px(1e5):.1f} {py(f(1e5)):.1f}" stroke="{color}" '
            f'stroke-width="2" stroke-dasharray="{dash}"/>')


out.append(straight(lambda w: R, INK, "2 3"))
out.append(straight(lambda w: w * L, BLUE, "8 4"))
out.append(straight(lambda w: 1 / (w * C), GREEN, "8 3 2 3"))
pts = " ".join(f"{px(w):.1f},{py(abs(series(w))):.1f}" for w in (10 ** (E0 + 2 * i / 100) for i in range(101)))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.6"/>')
out.append(f'<text x="{px(3.7e3):.0f}" y="{py(R) - 7:.1f}">resistor</text>')
out.append(f'<text x="{px(1.9e3):.0f}" y="{py(10):.1f}" fill="{BLUE}">coil</text>')
out.append(f'<text x="{px(4.2e4):.0f}" y="{py(38):.1f}" fill="{GREEN}">capacitor</text>')
out.append(f'<text x="{px(1.05e4):.0f}" y="{py(330):.1f}" fill="{RED}" text-anchor="middle">all three in series</text>')
# --- Right: complex plane ---
CX, CY, U = 500, 165, 2.1               # origin, pixels per ohm
xr = CX + U * R
out.append(f'<path d="M{CX - 25} {CY}H705M{CX} 25V310" stroke="{INK}" stroke-opacity=".6"/>')
out.append(f'<path d="M{xr:.1f} 25V310" stroke="{RED}" stroke-dasharray="3 4"/>')
out.append(f'<text x="705" y="{CY - 8}" text-anchor="end">Re Z, ohm</text>')
out.append(f'<text x="{CX - 8}" y="35" text-anchor="end">Im Z</text>')
for w, label in ((8000, "ω = 8000"), (12500, "ω = 12500")):
    z = series(w)
    x, y = CX + U * z.real, CY - U * z.imag
    n = abs(z)
    ux, uy = z.real / n, -z.imag / n
    bx, by = x - 11 * ux, y - 11 * uy
    out.append(f'<path d="M{CX} {CY}L{bx:.1f} {by:.1f}" stroke="{RED}" stroke-width="2.4"/>'
               f'<polygon points="{x:.1f},{y:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} {bx + 5 * uy:.1f},{by - 5 * ux:.1f}" '
               f'fill="{RED}"/>')
    sign = "+" if z.imag > 0 else "−"
    out.append(f'<text x="{x + 10:.1f}" y="{y - 3:.1f}">{label}</text>'
               f'<text x="{x + 10:.1f}" y="{y + 14:.1f}">20 {sign} {abs(z.imag):.0f}i</text>')
out.append(f'<circle cx="{xr:.1f}" cy="{CY}" r="4.5" fill="{RED}"/><text x="{xr + 10:.1f}" y="{CY + 18}">ω = 10000: 20</text>')
out.append(f'<text x="{CX - 12}" y="55" text-anchor="end">like a</text><text x="{CX - 12}" y="71" text-anchor="end">coil</text>')
out.append(f'<text x="{CX - 12}" y="285" text-anchor="end">like a</text><text x="{CX - 12}" y="301" text-anchor="end">capacitor</text>')
out.append("</svg>")

if __name__ == "__main__":
    for w in (8000, 10000, 12500):
        print(w, series(w), abs(series(w)))
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
