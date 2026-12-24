"""Transmission spectroscopy, and the habitable zone.

Left: a planet with an atmosphere in front of its star (not to scale): at a wavelength where the gas
absorbs, the opaque disk is larger. Middle: the resulting transit depth against wavelength for an
invented absorption line. Right: distances at which a planet receives between 1.1 and 0.36 of the
Earth's starlight, against the luminosity of the star, with a few planets.
Used by content/astrophysics/planetary-systems-and-exoplanets/exoplanet-atmospheres-and-habitability.md.
Run: python figures/astrophysics/planetary-systems-and-exoplanets/transmission-and-habitable-zone.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, OCHRE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A", "#5B7F3A"
W, H = 660, 350
X0, X1, Y0, Y1 = 400, 645, 280, 45
S_IN, S_OUT = 1.1, 0.36  # starlight at the edges, in units of what the Earth receives
PLANETS = [("Venus", 1, 0.723, "circle"), ("Earth", 1, 1.0, "square"), ("Mars", 1, 1.524, "circle"),
           ("Proxima b", 0.00155, 0.0485, "circle"), ("TRAPPIST-1 e", 0.00055, 0.0293, "circle")]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


# --- Left: two views of the same transit ---
for cx, r, label in ((85, 27, "between lines"), (245, 36, "inside a line")):
    out.append(f'<circle cx="{cx}" cy="95" r="62" fill="{OCHRE}" fill-opacity="0.35" stroke="{OCHRE}"/>'
               f'<circle cx="{cx}" cy="95" r="{r}" fill="{BLUE}" fill-opacity="0.75"/>'
               f'<circle cx="{cx}" cy="95" r="22" fill="{INK}"/>')
    if r < 36:
        out.append(f'<circle cx="{cx}" cy="95" r="36" fill="none" stroke="{BLUE}" stroke-dasharray="3 3"/>')
    text(cx, 24, label)
text(165, 178, "in a line the gas blocks a larger disk")
# depth against wavelength
gx0, gx1, gy0 = 45, 300, 300
pts = []
for i in range(61):
    u = i / 60
    pts.append(f"{gx0 + u * (gx1 - gx0):.1f},{245 - 38 * exp(-((u - 0.62) / 0.07) ** 2):.1f}")
out.append(f'<path d="M{gx0} 198V{gy0}H{gx1}" fill="none" stroke="{INK}"/>')
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{gx0} 272H{gx1}" stroke="{INK}" stroke-dasharray="5 4"/>')
text(gx0 + 8, 290, "solid planet alone", "start")
text(172, 322, "wavelength")
out.append(f'<text transform="translate(30 250) rotate(-90)" text-anchor="middle">transit depth</text>')


# --- Right: habitable zone ---
def px(a):
    return X0 + (log10(a) + 2) / 2.6 * (X1 - X0)


def py(lum):
    return Y0 - (log10(lum) + 4) / 5 * (Y0 - Y1)


lo, hi = 1e-4, 10
corner = [((lo / S_IN) ** 0.5, lo), ((lo / S_OUT) ** 0.5, lo), ((hi / S_OUT) ** 0.5, hi), ((hi / S_IN) ** 0.5, hi)]
out.append('<clipPath id="plot"><path d="M%d %dH%dV%dH%dz"/></clipPath>' % (X0, Y1, X1, Y0, X0))
out.append(f'<polygon points="{" ".join(f"{px(a):.1f},{py(l):.1f}" for a, l in corner)}" fill="{GREEN}" '
           f'fill-opacity="0.3" stroke="{GREEN}" clip-path="url(#plot)"/>')
for name, lum, a, kind in PLANETS:
    out.append(f'<circle cx="{px(a):.1f}" cy="{py(lum):.1f}" r="4"/>')
text(px(0.723) - 8, py(1) + 5, "Venus", "end")
text(px(1.0) - 12, py(1) - 11, "Earth")
text(px(1.524) + 8, py(1) + 5, "Mars", "start")
text(px(0.0485) + 26, py(0.00155) + 5, "Proxima b", "start")
text(px(0.0293) + 26, py(0.00055) + 10, "TRAPPIST-1 e", "start")
out.append(f'<path d="M{px(0.0485) + 6:.1f} {py(0.00155):.1f}h17M{px(0.0293) + 6:.1f} {py(0.00055) + 1:.1f}l17 4" stroke="{INK}"/>')
ticks = "".join(f"M{px(a):.1f} {Y0}v5" for a in (0.01, 0.1, 1))
ticks += "".join(f"M{X0} {py(10.0**d):.1f}h-5" for d in range(-4, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for a in (0.01, 0.1, 1):
    text(px(a), Y0 + 20, f"{a:g}")
for d, s in zip(range(-4, 2), ("0.0001", "0.001", "0.01", "0.1", "1", "10")):
    text(X0 - 8, py(10.0**d) + 5, s, "end")
text((X0 + X1) / 2, Y0 + 42, "distance from the star (AU)")
text(X0 - 50, 28, "luminosity of the star (Suns)", "start")
text(px(0.075), py(0.12), "too hot")
text(px(1.2), py(0.03), "too cold")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
