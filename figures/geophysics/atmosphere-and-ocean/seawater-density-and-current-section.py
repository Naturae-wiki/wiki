"""Density of sea water at the surface, and a two-layer section across a geostrophic current.

Left: contours of density minus 1000 kg/m^3 from the one-atmosphere EOS-80 equation of state.
Right: surface and interface for a 1 m/s current, 100 km wide, at 35 degrees latitude.
Used by content/geophysics/atmosphere-and-ocean/physical-oceanography.md.
Writes a small hand-built SVG next to this script.
"""
from math import radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 320


def rho(S, T):
    """EOS-80 density at atmospheric pressure (S practical salinity, T in deg C)."""
    w = (999.842594 + 6.793952e-2 * T - 9.095290e-3 * T**2 + 1.001685e-4 * T**3
         - 1.120083e-6 * T**4 + 6.536332e-9 * T**5)
    a = 8.24493e-1 - 4.0899e-3 * T + 7.6438e-5 * T**2 - 8.2467e-7 * T**3 + 5.3875e-9 * T**4
    b = -5.72466e-3 + 1.0227e-4 * T - 1.6546e-6 * T**2
    return w + a * S + b * S**1.5 + 4.8314e-4 * S * S


def salinity(r, T):
    """Salinity at which water of temperature T has density r (bisection)."""
    lo, hi = 0.0, 60.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if rho(m, T) < r else (lo, m)
    return lo


X = lambda s: 52 + 230 * (s - 32) / 6
Y = lambda t: 262 - 226 * t / 30
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}"><path d="M52 36H282V262H52Z'
     + "".join(f"M{X(s):.1f} 262v4" for s in (32, 34, 36, 38))
     + "".join(f"M52 {Y(t):.1f}h-4" for t in (0, 10, 20, 30)) + '"/>']
labels = []
for sig in range(19, 31):
    pts = [(salinity(1000 + sig, t / 2), t / 2) for t in range(61)]
    pts = [(s, t) for s, t in pts if 32 <= s <= 38]
    if len(pts) > 2:
        o.append('<polyline points="' + " ".join(f"{X(s):.1f},{Y(t):.1f}" for s, t in pts[::2] + [pts[-1]])
                 + f'" stroke-width="{1.8 if sig % 2 == 0 else 0.8}"/>')
        if sig in (22, 24, 26, 28):
            t = {22: 25, 24: 19.5, 26: 13, 28: 4}[sig]
            s = salinity(1000 + sig, t)
            labels.append(f'<rect x="{X(s) - 10:.1f}" y="{Y(t) - 9:.1f}" width="20" height="17" fill="#fff"/>'
                          f'<text x="{X(s):.1f}" y="{Y(t) + 5:.1f}" text-anchor="middle">{sig}</text>')
o.append("</g>")
o += labels
x, y = X(35.3), Y(22)
o.append(f'<path d="M{x:.1f} {y:.1f}V{Y(13):.1f}m-5 -9l5 9l5 -9" fill="none" stroke="{BLUE}" stroke-width="3"/>'
         f'<path d="M{x:.1f} {y:.1f}H{X(36.7):.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="6 3"/>'
         f'<path d="M{X(36.7) - 9:.1f} {y - 5:.1f}l9 5l-9 5" fill="none" stroke="{RED}" stroke-width="3"/>'
         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}"/>')
o.append('<g text-anchor="middle"><text x="167" y="308">salinity, g/kg</text>'
         '<text transform="translate(16 149) rotate(-90)">temperature, °C</text>'
         '<text x="167" y="24" font-weight="bold">density − 1000, in kg/m³</text>')
o += [f'<text x="{X(s):.0f}" y="281">{s}</text>' for s in (32, 34, 36, 38)]
o.append("</g>")
o += [f'<text x="44" y="{Y(t) + 5:.0f}" text-anchor="end">{t}</text>' for t in (0, 10, 20, 30)]

f = 2 * 7.292e-5 * sin(radians(35))
rise = f * 1.0 / 9.81 * 1e5                          # m, across 100 km
drop = 1026 / 2 * rise                               # m, of the interface
XL, XR, Y0, S = 382, 612, 84, 178 / 900              # S: pixels per metre of depth
up = 300 * rise * S
za, zb = Y0 + 200 * S, Y0 + (200 + drop) * S
o.append(f'<path d="M{XL} {Y0}L{XR} {Y0 - up:.1f}V{zb:.1f}L{XL} {za:.1f}Z" fill="{RED}" fill-opacity="0.13"/>'
         f'<path d="M{XL} {za:.1f}L{XR} {zb:.1f}V262H{XL}Z" fill="{BLUE}" fill-opacity="0.22"/>'
         f'<g fill="none" stroke="{INK}"><path d="M{XL} {Y0}L{XR} {Y0 - up:.1f}" stroke-width="2"/>'
         f'<path d="M{XL} {za:.1f}L{XR} {zb:.1f}" stroke-width="2"/>'
         f'<path d="M{XL} {Y0}H{XR}" stroke-dasharray="3 4"/><path d="M{XL} {Y0}V262H{XR}V{Y0 - up:.1f}"/>'
         f'<path d="' + "".join(f"M{XL} {Y0 + d * S:.1f}h-4" for d in (0, 400, 800)) + '"/>')
for cx in (450, 505, 560):
    o.append(f'<circle cx="{cx}" cy="102" r="8" stroke-width="1.6"/>'
             f'<path d="M{cx - 5.6} 96.4l11.2 11.2m0 -11.2l-11.2 11.2" stroke-width="1.6"/>')
o.append("</g>")
o += [f'<text x="{XL - 8}" y="{Y0 + d * S + 5:.0f}" text-anchor="end">{d}</text>' for d in (0, 400, 800)]
o.append('<text x="520" y="141" text-anchor="middle" font-size="13">light, 1 m/s</text>'
         '<text x="456" y="216" text-anchor="middle">dense, at rest</text>'
         '<g text-anchor="middle"><text x="497" y="24" font-weight="bold">section across a current</text>'
         '<text transform="translate(340 172) rotate(-90)">depth, m</text>'
         f'<text x="{XL}" y="281">0</text><text x="{XR}" y="281">100</text>'
         '<text x="497" y="308">distance, km</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
