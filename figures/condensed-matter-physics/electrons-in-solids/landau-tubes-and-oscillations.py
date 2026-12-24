"""De Haas-van Alphen effect for a spherical Fermi surface (F = 500 T, mass 0.2 m_e, no spin splitting).

Left: section of the Fermi sphere and of the Landau tubes at B = F/6; tube n has radius sqrt(2n+1)/l_B.
Right: oscillating magnetization against 1/B at 2 K and 12 K, without collisions, from the series
    M ~ sqrt(B) sum_p (-1)^(p+1) p^(-3/2) sin(2 pi p F/B - pi/4) x_p/sinh x_p,  x_p = 2 pi^2 p k_B T m/(hbar e B),
obtained by integrating the two-dimensional sawtooth over the wave number along the field.
Used by content/condensed-matter-physics/electrons-in-solids/de-haas-van-alphen-effect.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/landau-tubes-and-oscillations.py
"""
from math import pi, sin, sinh, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 720, 340
F, MASS = 500.0, 0.2
CX, CY, R = 160, 166, 106                 # Fermi sphere on the left
X0, X1, Y0, Y1 = 380, 700, 276, 56        # right plot
A, B_ = 0.0920, 0.1080                    # range of 1/B in 1/T


def m_osc(inv, temp):
    s = 0.0
    for p in range(1, 60):
        x = 14.693 * p * temp * MASS * inv
        s += (-1) ** (p + 1) * p**-1.5 * sin(2 * pi * p * F * inv - pi / 4) * (x / sinh(x) if x < 300 else 0)
    return s / sqrt(inv * 10)


def px(inv):
    return X0 + (inv - A) / (B_ - A) * (X1 - X0)


def py(m):
    return (Y0 + Y1) / 2 - m / 1.5 * (Y0 - Y1) / 2


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 3"/>')
occ = empty = ""
for n in range(7):
    r = R * sqrt((n + 0.5) / 6)
    for x in (CX - r, CX + r):
        if r < R:
            h = sqrt(R * R - r * r)
            occ += f"M{x:.1f} {CY - h:.1f}V{CY + h:.1f}"
            empty += f"M{x:.1f} {CY - 124}V{CY - h:.1f}M{x:.1f} {CY + h:.1f}V{CY + 124}"
        else:
            empty += f"M{x:.1f} {CY - 124}V{CY + 124}"
out.append(f'<path d="{empty}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
out.append(f'<path d="{occ}" stroke="{RED}" stroke-width="2.6"/>')
out.append(f'<path d="M22 {CY + 60}V{CY - 60}M17 {CY - 51}L22 {CY - 60}L27 {CY - 51}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
out.append(text(22, CY - 68, "B"))
out += [text(CX, 18, "Landau tubes cut by the Fermi sphere"),
        text(CX, 310, "solid: occupied parts of the tubes", RED), text(CX, 328, "dashed circle: Fermi surface without field", BLUE)]

ticks = "".join(f"M{px(v / 1000):.1f} {Y0}v4" for v in range(92, 109, 4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 3"/>')
for temp, style in ((2, f'stroke="{BLUE}" stroke-width="2"'), (12, f'stroke="{RED}" stroke-width="2" stroke-dasharray="5 3"')):
    pts = "L".join(f"{px(A + (B_ - A) * i / 320):.1f} {py(m_osc(A + (B_ - A) * i / 320, temp)):.1f}" for i in range(321))
    out.append(f'<path d="M{pts}" fill="none" {style}/>')
out += [text(px(v / 1000), Y0 + 17, f"{v / 1000:.3f}") for v in range(92, 109, 4)]
out.append(text((X0 + X1) / 2, Y0 + 38, '1/B (1/T)'))
out.append(f'<text transform="translate(366 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">oscillating magnetization</text>')
# one period, between the zero-phase points F/B = 50 and 51
xa, xb = px(49.125 / F), px(50.125 / F)
out.append(f'<path d="M{xa:.1f} 48H{xb:.1f}M{xa:.1f} 43v10M{xb:.1f} 43v10" stroke="{INK}" stroke-width="1.3"/>')
out.append(text((xa + xb) / 2, 38, '1/F'))
out.append(f'<path d="M400 14h26" stroke="{BLUE}" stroke-width="2"/><path d="M500 14h26" stroke="{RED}" stroke-width="2" stroke-dasharray="5 3"/>')
out += [text(432, 18, "2 K", BLUE, "start"), text(532, 18, "12 K", RED, "start"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
