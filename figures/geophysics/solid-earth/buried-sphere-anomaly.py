"""Vertical gravity anomaly of a buried sphere, for the same excess mass at two depths.

Sphere of radius 50 m and density contrast +500 kg/m^3 (excess mass 2.62e8 kg), with its centre
at 100 m and at 200 m. The anomaly is dg_z(x) = G dM z / (x^2 + z^2)^(3/2); its half-maximum
half-width is 0.766 z. Top: anomaly profiles in mGal. Bottom: cross-section, to scale.
Used by content/geophysics/solid-earth/gravimetry.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/solid-earth/buried-sphere-anomaly.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
G = 6.674e-11
A, DRHO = 50.0, 500.0
DM = 4 / 3 * pi * A**3 * DRHO
CASES = [(100.0, RED, ""), (200.0, BLUE, "8 4")]   # depth, colour, dash pattern
X_MAX, G_MAX = 400.0, 0.2                           # metres, mGal
W, H = 640, 400
X0, X1 = 70, 610                                    # pixel columns of x = -X_MAX and +X_MAX
TOP_Y0, TOP_Y1 = 200, 30                            # top plot: 0 mGal and G_MAX
SURF, Z_PX = 250, 0.55                              # bottom: ground row, pixels per metre


def dgz(x, z):
    """Vertical anomaly in mGal at horizontal offset x (m) over a sphere centred at depth z."""
    return G * DM * z / (x * x + z * z) ** 1.5 * 1e5


def px(x):
    return round(X0 + (x + X_MAX) / (2 * X_MAX) * (X1 - X0))


def py(g):
    return round(TOP_Y0 - g / G_MAX * (TOP_Y0 - TOP_Y1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}" stroke-linejoin="round">']
# top axes
out.append(f'<path d="M{X0} {TOP_Y1}V{TOP_Y0}H{X1}"/>')
ticks = "".join(f"M{px(x)} {TOP_Y0}v4" for x in range(-400, 401, 100))
ticks += "".join(f"M{X0} {py(g / 20)}h-4" for g in range(0, 5))
out.append(f'<path d="{ticks}"/>')
for z, color, dash in CASES:
    pts = " ".join(f"{px(x)},{py(dgz(x, z))}" for x in range(-400, 401, 8))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
    half = dgz(0, z) / 2
    xh = z * sqrt(2 ** (2 / 3) - 1)
    out.append(f'<path d="M{px(-xh)} {py(half)}H{px(xh)}M{px(-xh)} {py(half) - 4}v8'
               f'M{px(xh)} {py(half) - 4}v8" stroke="{color}"/>')
# bottom: ground, spheres
out.append(f'<rect x="{X0}" y="{SURF}" width="{X1 - X0}" height="{H - SURF - 8}" '
           f'fill="#efe9df" stroke="none"/>')
out.append(f'<path d="M{X0} {SURF}H{X1}" stroke-width="1.5"/>')
r_px = round(A * Z_PX)
for z, color, dash in CASES:
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{px(0)}" cy="{round(SURF + z * Z_PX)}" r="{r_px}" stroke="{color}" '
               f'stroke-width="2"{style}/>')
out.append(f'<path d="M{px(0)} {SURF}V{round(SURF + 200 * Z_PX)}" stroke-dasharray="2 3"/>')
out.append("</g>")
# station markers along the ground
for x in range(-350, 351, 50):
    out.append(f'<polygon points="{px(x)},{SURF} {px(x) - 4},{SURF - 7} {px(x) + 4},{SURF - 7}" '
               f'fill="{INK}"/>')
# labels
out.append('<g text-anchor="middle">')
for x in range(-400, 401, 100):
    out.append(f'<text x="{px(x)}" y="{TOP_Y0 + 17}">{str(x).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{TOP_Y0 + 34}" font-size="11">horizontal distance '
           f'(m); triangles: gravimeter stations</text>')
out.append(f'<text transform="translate(18 {(TOP_Y0 + TOP_Y1) // 2}) rotate(-90)">'
           f'anomaly (mGal)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for g in range(0, 5):
    out.append(f'<text x="{X0 - 7}" y="{py(g / 20) + 4}">{g / 20:.2f}</text>')
out.append("</g>")
for z, color, dash in CASES:
    xh = z * sqrt(2 ** (2 / 3) - 1)
    lx, ly = (px(xh) + 8, py(dgz(0, z) / 2) + 4) if z < 150 else (px(165), py(0.05))
    out.append(f'<text x="{lx}" y="{ly}" fill="{color}">'
               f'half width {xh:.0f} m</text>')
    out.append(f'<text x="{px(0) + r_px + 8}" y="{round(SURF + z * Z_PX) + 4}" fill="{color}">'
               f'centre at {z:.0f} m, peak {dgz(0, z):.3f} mGal</text>')
out.append(f'<text x="{X0 + 6}" y="{H - 16}">excess mass {DM:.2e} kg'.replace("e+08", "×10⁸")
           + '</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
