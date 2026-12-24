"""The two ingredients of the FLRW metric: spatial curvature and the scale factor.

Left: the radius S_k that gives the circumference 2 pi S_k of a circle whose radius, measured
along the surface, is chi, for the three homogeneous and isotropic spaces: closed
(S = R sin(chi/R)), flat (S = chi) and open (S = R sinh(chi/R)). Markers at chi = R.
Right: the same comoving grid of galaxies at scale factor a = 0.5 and a = 1; coordinates do not
change, every proper distance doubles.
Used by content/cosmology/homogeneous-universe/flrw-metric.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/flrw-geometries.py
"""
from math import pi, sin, sinh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 320
X0, X1, Y0, Y1 = 52, 330, 268, 22
CHI_MAX, S_MAX = pi, 3.6            # both in units of the curvature radius R

# name, S_k(chi) in units of R, colour, dash pattern, marker
SPACES = [
    ("open", sinh, BLUE, "9 3 2 3", "triangle"),
    ("flat", lambda chi: chi, INK, "", "circle"),
    ("closed", sin, RED, "6 4", "square"),
]


def px(chi):
    return X0 + chi / CHI_MAX * (X1 - X0)


def py(s):
    return Y0 - s / S_MAX * (Y0 - Y1)


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.0f}" y="{y - 4.5:.0f}" width="9" height="9" fill="{color}"/>'
    pts = f"{x:.0f},{y - 6:.0f} {x - 6:.0f},{y + 4:.0f} {x + 6:.0f},{y + 4:.0f}"
    return f'<polygon points="{pts}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']

# --- Left: S_k(chi) ---
ticks = "".join(f"M{px(c):.0f} {Y0}v4" for c in (0, 1, 2, 3, pi))
ticks += "".join(f"M{X0} {py(s):.0f}h-4" for s in range(4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}"/>')
ends = {}
for name, s_k, color, dashes, kind in SPACES:
    pts = [(i * CHI_MAX / 60, s_k(i * CHI_MAX / 60)) for i in range(61)]
    pts = [(c, s) for c, s in pts if s <= S_MAX]
    ends[name] = pts[-1]
    line = " ".join(f"{px(c):.0f},{py(s):.0f}" for c, s in pts)
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(f'<polyline points="{line}" stroke="{color}" stroke-width="2"{style}/>')
out.append("</g>")
for name, s_k, color, dashes, kind in SPACES:
    out.append(marker(kind, px(1), py(s_k(1)), color))

# --- Right: a comoving grid at two scale factors ---
CX, CY, CELL = (422, 560), 150, 44   # centres of the two grids; cell size at a = 1 in pixels
for cx, a in zip(CX, (0.5, 1.0)):
    step = CELL * a
    grid = "".join(f"M{cx - step:.0f} {CY + j * step:.0f}h{2 * step:.0f}"
                   f"M{cx + j * step:.0f} {CY - step:.0f}v{2 * step:.0f}" for j in (-1, 0, 1))
    out.append(f'<path d="{grid}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            out.append(f'<circle cx="{cx + i * step:.0f}" cy="{CY + j * step:.0f}" r="4" '
                       f'fill="{GREEN}"/>')
    # proper distance between two neighbouring galaxies on the bottom row
    yb = CY + step + 14
    out.append(f'<path d="M{cx - step:.0f} {yb:.0f}h{step:.0f}m0 -4v8M{cx - step:.0f} '
               f'{yb - 4:.0f}v8" fill="none" stroke="{RED}"/>')
    out.append(f'<text x="{cx - step / 2:.0f}" y="{yb + 17:.0f}" text-anchor="middle" '
               f'fill="{RED}">{a * 100:.0f} Mpc</text>')
    out.append(f'<text x="{cx:.0f}" y="{CY - CELL - 22}" text-anchor="middle">scale factor '
               f'{a:g}</text>')
out.append(f'<text x="{(CX[0] + CX[1]) // 2}" y="{Y0 + 38}" text-anchor="middle">same comoving '
           f'coordinates, distances × 2</text>')

# --- Text of the left panel ---
out.append('<g text-anchor="middle">')
for c, label in ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (pi, "π")):
    out.append(f'<text x="{px(c) + (5 if c == pi else 0):.0f}" y="{Y0 + 17}">{label}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">radial proper distance χ / R</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'circumference / 2π, in units of R</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for s in range(4):
    out.append(f'<text x="{X0 - 7}" y="{py(s) + 4:.0f}">{s}</text>')
c, s = ends["open"]
out.append(f'<text x="{px(c) - 12:.0f}" y="{py(s) + 16:.0f}" fill="{BLUE}">open, R sinh(χ/R)</text>')
out.append("</g>")
c, s = ends["flat"]
out.append(f'<text x="{px(c) - 40:.0f}" y="{py(s) + 44:.0f}">flat, χ</text>')
out.append(f'<text x="{px(1.75):.0f}" y="{py(sin(1.75)) - 9:.0f}" fill="{RED}">closed, R sin(χ/R)'
           f'</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
