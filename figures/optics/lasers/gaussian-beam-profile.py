"""A Gaussian beam near its waist, computed from w(z) and R(z).

Left: the radius w(z) on both sides of the waist, its asymptotes, and the wavefronts, in units of the
Rayleigh range z_R along the beam and of the waist radius w0 across it. The wavefront curvature is
exaggerated (at true scale it would be too small to see). Right: intensity against distance from
the axis at the waist and at one Rayleigh range, for the same power.
Used by content/optics/lasers/gaussian-beams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/lasers/gaussian-beam-profile.py
"""
from math import exp, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
X0, Y0, SZ, SR = 205, 140, 66, 33       # left: waist position, pixels per z_R and per w0
ZMAX = 2.8
RATIO = 8.0                             # z_R / w0 used for the shape of the wavefronts
EXAG = 6                                # exaggeration of their bulge


def w(z):
    return sqrt(1 + z * z)


def px(z):
    return X0 + SZ * z


def py(r):
    return Y0 - SR * r


def poly(pts, style):
    return ('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            + f'" fill="none" {style}/>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: envelope, asymptotes, wavefronts ---
zs = [i / 10 for i in range(-28, 29)]
edge = [(px(z), py(w(z))) for z in zs]
low = [(px(z), py(-w(z))) for z in zs]
out.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in edge + low[::-1])
           + f'" fill="{RED}" fill-opacity="0.12"/>')
out.append(poly(edge, f'stroke="{RED}" stroke-width="2"') + poly(low, f'stroke="{RED}" stroke-width="2"'))
for s in (1, -1):
    out.append(f'<path d="M{px(-ZMAX):.1f} {py(-s * ZMAX):.1f}L{px(ZMAX):.1f} {py(s * ZMAX):.1f}" '
               f'stroke="{INK}" stroke-dasharray="5 4"/>')
out.append(f'<path d="M{px(-ZMAX) - 6:.1f} {Y0}H{px(ZMAX) + 14:.1f}m-7 -4l7 4l-7 4" fill="none" stroke="{INK}"/>')
for z0 in (-2.4, -1.6, -0.8, 0, 0.8, 1.6, 2.4):
    # On a wavefront k z + k r^2 / 2R is constant: z = z0 - r^2 / 2R, lengths in w0, then back to z_R.
    curv = z0 / (z0 * z0 + 1) / RATIO                       # 1/R in units of 1/w0
    rs = [w(z0) * i / 8 for i in range(-8, 9)]
    out.append(poly([(px(z0 - r * r * curv / 2 / RATIO * EXAG), py(r)) for r in rs],
                    f'stroke="{BLUE}" stroke-width="1.5"'))
# Waist and Rayleigh range
out.append(f'<path d="M{px(1):.1f} {py(-w(1)) + 3:.1f}V{H - 45}M{px(0)} {py(-1) + 3:.1f}V{H - 45}" '
           f'stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{px(0) + 1} {H - 52}H{px(1) - 1:.1f}M{px(0) + 7} {H - 56}l-6 4l6 4'
           f'M{px(1) - 7:.1f} {H - 56}l6 4l-6 4" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{px(0.5):.1f}" y="{H - 30}" text-anchor="middle">Rayleigh range</text>')
out.append(f'<text x="{px(0)}" y="{py(1) - 32:.1f}" text-anchor="middle">waist</text>'
           f'<path d="M{px(0)} {py(1) - 28:.1f}V{py(1) - 4:.1f}m-4 -6l4 6l4 -6" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{px(-0.6):.1f}" y="22" text-anchor="middle" fill="{BLUE}">thin lines: wavefronts</text>')

# --- Right: intensity profiles ---
A, B, SX, SI = 445, 245, 62, 195         # origin, pixels per w0, pixels per unit intensity


def prof(r, z):
    return exp(-2 * r * r / w(z) ** 2) / w(z) ** 2


out.append(f'<path d="M{A} 40V{B}H{A + 3.2 * SX:.1f}' + "".join(f"M{A + SX * t} {B}v5" for t in (1, 2, 3))
           + "".join(f"M{A} {B - SI * t:.1f}h-5" for t in (0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
for z, style in ((0, f'stroke="{RED}" stroke-width="2"'),
                 (1, f'stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 4"')):
    out.append(poly([(A + SX * i / 10, B - SI * prof(i / 10, z)) for i in range(33)], style))
    x, y = A + SX * w(z), B - SI * prof(w(z), z)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED if z == 0 else GREEN}"/>')
out.append(f'<text x="{A + 40}" y="82" fill="{RED}">at the waist</text>'
           f'<text x="{A + 62}" y="170" fill="{GREEN}">one Rayleigh</text>'
           f'<text x="{A + 62}" y="186" fill="{GREEN}">range away</text>')
for t in range(4):
    out.append(f'<text x="{A + SX * t}" y="{B + 19}" text-anchor="middle">{t}</text>')
for t in (0, 0.5, 1):
    out.append(f'<text x="{A - 9}" y="{B - SI * t + 5:.1f}" text-anchor="end">{t:g}</text>')
out.append(f'<text x="{A + 84}" y="{H - 14}" text-anchor="middle">distance from the axis / waist radius</text>'
           f'<text x="{A - 30}" y="24">relative intensity</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
