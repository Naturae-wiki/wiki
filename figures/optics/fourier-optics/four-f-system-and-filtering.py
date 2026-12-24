"""Two-lens (4f) imaging system and the effect of masks in its Fourier plane.

Top: paraxial rays of the orders -1, 0, +1 of a grating through two equal lenses; every order is a
spot in the Fourier plane, and the image is inverted. Bottom: image intensity of a grating with
equal bars and gaps, computed from its Fourier series, for three sets of transmitted orders.
Used by content/optics/fourier-optics/image-formation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/fourier-optics/four-f-system-and-filtering.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 410
XS = (60, 195, 330, 465, 600)   # object, lens 1, Fourier plane, lens 2, image
YA, SPOT = 104, 42              # row of the axis; height of the first order in the Fourier plane
ORDERS = [(1, RED, "7 4"), (0, INK, ""), (-1, BLUE, "2 3")]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none">',
       f'<path d="M30 {YA}H630" stroke="{INK}" stroke-width=".7" stroke-dasharray="10 3 2 3"/>']
for m, color, dash in ORDERS:
    d = ""
    for y0 in (20, -20):        # two object points; heights positive upwards
        ys = (y0, y0 + m * SPOT, m * SPOT, m * SPOT - y0, -y0)
        d += "M" + "L".join(f"{x} {YA - y}" for x, y in zip(XS, ys))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="1.4"{extra}/>')
for x in (XS[1], XS[3]):        # lenses
    out.append(f'<path d="M{x} {YA - 74}q12 74 0 148q-12 -74 0 -148z" stroke="{INK}" '
               f'stroke-width="1.5" fill="{BLUE}" fill-opacity=".15"/>')
bars = "".join(f"M{XS[0]} {YA - 30 + 12 * i}v6" for i in range(6))
out.append(f'<path d="{bars}M{XS[4]} {YA - 32}v64" stroke="{INK}" stroke-width="4"/>')
out.append(f'<path d="M{XS[2]} {YA - 66}v132" stroke="{INK}" stroke-dasharray="3 3"/>')
dims = "".join(f"M{a + 3} 192H{b - 3}m-5 -3l5 3l-5 3M{a + 8} 189l-5 3l5 3" for a, b in zip(XS, XS[1:]))
out.append(f'<path d="{dims}" stroke="{INK}"/>')

# Fourier coefficients of a 0/1 grating with equal bars and gaps, open part centred on x = 0.
def coeff(m):
    return 0.5 if m == 0 else sin(pi * m / 2) / (pi * m)


def intensity(u, orders):
    return sum(coeff(m) * cos(2 * pi * m * u) for m in orders) ** 2


PANELS = [("orders up to 15", range(-15, 16)), ("orders −1, 0, +1", (-1, 0, 1)),
          ("0 blocked: −1, +1", (-1, 1))]
Y0, SY = 368, 78                # base row, pixels per unit intensity
for i, (_, orders) in enumerate(PANELS):
    x0 = 48 + 210 * i
    n = 160 if i == 0 else 80
    pts = " ".join(f"{x0 + 180 * k / n:.1f},{Y0 - SY * intensity(3 * k / n - 1.5, orders):.1f}"
                   for k in range(n + 1))
    out.append(f'<path d="M{x0} 262V{Y0}h180" stroke="{INK}"/>')
    ideal = "".join(f"M{x0 + 60 * j + 15} {Y0}v-{SY}h30v{SY}" for j in range(3))
    out.append(f'<path d="{ideal}" stroke="{INK}" stroke-opacity=".55" stroke-dasharray="2 3"/>')
    out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>')
out.append("</g>")
for m, color, _ in ORDERS:
    out.append(f'<circle cx="{XS[2]}" cy="{YA - m * SPOT}" r="4.5" fill="{color}"/>')
    out.append(f'<text x="{XS[2] + 9}" y="{YA - m * SPOT - 9}" fill="{color}">'
               f'{ {1: "+1", 0: "0", -1: "−1"}[m]}</text>')
out.append('<g text-anchor="middle">')
for x, t in zip(XS, ("object", "lens 1", "Fourier plane", "lens 2", "image")):
    out.append(f'<text x="{x}" y="20">{t}</text>')
for a, b in zip(XS, XS[1:]):
    out.append(f'<text x="{(a + b) / 2}" y="209" font-style="italic">f</text>')
for i, (label, _) in enumerate(PANELS):
    out.append(f'<text x="{138 + 210 * i}" y="248">{label}</text>')
    out.append(f'<text x="{138 + 210 * i}" y="388">position</text>')
out.append(f'<text transform="translate(20 {Y0 - 52}) rotate(-90)">intensity</text></g>')
for v in (0, 1):
    out.append(f'<text x="42" y="{Y0 - SY * v + 4}" text-anchor="end">{v}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
