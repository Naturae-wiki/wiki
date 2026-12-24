"""Field of a circular current loop compared with that of the ideal dipole of the same moment.

Left: field lines in a plane through the axis, for the loop (solid) and for the ideal dipole
(dashed). Each dashed line encloses the same flux as the solid one that it approaches: with
psi = rho A_phi (in units mu0 I a), the ideal line is r = L sin^2(theta), L = a / (4 psi).
Right: exact field divided by the dipole field, on the axis and in the plane of the loop.
Used by content/electromagnetism/magnetostatics/magnetic-dipole.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/loop-and-ideal-dipole.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
N = 240
ANGLES = [(cos(2 * pi * (i + 0.5) / N), 2 * pi / N) for i in range(N)]


def field(x, z):
    """(B_rho, B_z) of a loop of unit radius, in units mu0 I / a (Biot-Savart sum)."""
    bx = bz = 0.0
    for c, d in ANGLES:
        r3 = (x * x + z * z + 1 - 2 * x * c) ** 1.5
        bx += z * c / r3 * d
        bz += (1 - x * c) / r3 * d
    return bx / (4 * pi), bz / (4 * pi)


def psi(x, z):
    """Flux function rho A_phi, in units mu0 I a."""
    return x / (4 * pi) * sum(c * d / sqrt(x * x + z * z + 1 - 2 * x * c) for c, d in ANGLES)


def trace(x, z, h=0.03):
    """Follow the field from (x, 0) outside the loop, downwards, until it crosses z = 0 inside."""
    pts = [(x, z)]

    def unit(x, z):
        b = field(x, z)
        n = hypot(*b)
        return b[0] / n, b[1] / n

    for _ in range(3000):
        k1 = unit(x, z)
        k2 = unit(x + h / 2 * k1[0], z + h / 2 * k1[1])
        x, z = x + h * k2[0], z + h * k2[1]
        pts.append((x, z))
        if z >= 0 and len(pts) > 3:
            break
    return pts


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, width=1.8, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{style}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: field lines ---
CX, CZ, S = 172, 146, 33          # centre of the loop, pixels per loop radius
out.append(f'<clipPath id="p"><rect x="8" y="8" width="328" height="276"/></clipPath><g clip-path="url(#p)">')
for x0 in (1.45, 2.2, 3.4, 6.5):
    big = 1 / (4 * psi(x0, 0))
    ideal = [(big * sin(t) ** 3, big * sin(t) ** 2 * cos(t)) for t in (pi * i / 40 for i in range(41))]
    line = trace(x0, 0.0)
    line = line[::max(1, len(line) // 24)] + [(line[-1][0], 0.0)]
    line += [(x, -z) for x, z in line[-2::-1]]      # the upper half is the mirror image
    for s in (-1, 1):
        out.append(poly([(CX + s * S * x, CZ - S * z) for x, z in ideal], BLUE, 1.3, "5 4"))
        out.append(poly([(CX + s * S * x, CZ - S * z) for x, z in line], RED))
        if x0 < 5:                     # outside the loop the field points down
            out.append(f'<path d="M0 5L-4 -4H4z" transform="translate({CX + s * S * x0:.1f} {CZ:.1f})" fill="{RED}"/>')
out.append(f'<path d="M{CX} 284V8" stroke="{RED}" stroke-width="1.8"/>')
out.append(f'<path d="M0 -6L-4 4H4z" transform="translate({CX} 40)" fill="{RED}"/></g>')
for s in (-1, 1):
    out.append(f'<circle cx="{CX + s * S}" cy="{CZ}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<circle cx="{CX - S}" cy="{CZ}" r="2" fill="{INK}"/>')
out.append(f'<path d="M{CX + S - 4} {CZ - 4}l8 8m0 -8l-8 8" stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<path d="M58 312h30" stroke="{RED}" stroke-width="1.8"/>'
           f'<path d="M168 312h30" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
out.append(text(94, 316.5, "loop", RED, "start"))
out.append(text(204, 316.5, "ideal dipole", BLUE, "start"))

# --- Right: ratio to the dipole field ---
X0, X1, YB, YT = 402, 644, 272, 20
RMIN, RMAX, VMAX = 0.0, 8.0, 2.0


def px(r):
    return X0 + (r - RMIN) / (RMAX - RMIN) * (X1 - X0)


def py(v):
    return YB - v / VMAX * (YB - YT)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(r):.1f} {YB}v4" for r in range(0, 9, 2))
           + "".join(f"M{X0} {py(v):.1f}h-4" for v in (0, 0.5, 1, 1.5, 2)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{X1}" stroke="{INK}" stroke-dasharray="2 4"/>')
axis = [(px(r / 5), py((1 + (5 / r) ** 2) ** -1.5 if r else 0)) for r in range(41)]
out.append(poly(axis, RED, 2.4))
# In the plane of the loop the dipole field is -m/(4 pi r^3), with m = pi in these units.
plane = [(r, -field(r, 0)[1] * 4 * r ** 3) for r in (1.55 + 0.05 * i for i in range(130)) if r <= RMAX]
out.append(poly([(px(r), py(v)) for r, v in plane if v <= VMAX], BLUE, 2.4, "8 4"))
out.append(text(px(2.5), py(1.42), "in the plane of the loop", BLUE, "start"))
out.append(text(px(2.6), py(0.62), "on the axis", RED, "start"))
for r in range(0, 9, 2):
    out.append(text(px(r), YB + 18, str(r)))
for v in (0, 0.5, 1, 1.5, 2):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 42, "distance over radius, r / a"))
out.append(f'<text transform="translate(362 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'exact field / dipole field</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
