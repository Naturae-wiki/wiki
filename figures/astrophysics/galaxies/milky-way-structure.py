"""Schematic, to-scale map of the Milky Way: face-on (left) and edge-on (right).

Left: the disk seen from the north galactic pole, with the central bar, the Sun on its nearly
circular orbit of radius R0 and the directions of galactic longitude l = 0, 90, 180 and 270
degrees as seen from the Sun. Right: the same Galaxy seen edge-on, with the thin disk, the
bulge, and the roughly spherical halo traced by globular clusters. Lengths are in kiloparsecs
and drawn to scale; the bar angle and the positions of the globular clusters are illustrative
(the clusters are drawn from a centrally concentrated distribution with a fixed seed).
Used by content/astrophysics/galaxies/milky-way.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/galaxies/milky-way-structure.py
"""
import random
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340

R0 = 8.2          # kpc, Sun to Galactic Centre
R_DISK = 13.4     # kpc, half of the 26.8 kpc isophotal diameter of the stellar disk
H_THIN = 0.3      # kpc, scale height of the thin disk
BAR_HALF = 3.0    # kpc, illustrative half-length of the bar (estimates: 1 to 5 kpc)
BAR_ANGLE = 30.0  # degrees between the bar and the Sun-centre line (estimates: 10 to 50)
R_BULGE = 1.5     # kpc, illustrative radius of the bulge in the edge-on view
R_HALO = 20.0     # kpc, radius of the dashed circle marking the inner stellar halo

SA, CXA, CYA = 9.0, 165, 158   # face-on panel: pixels per kpc and centre
SB, CXB, CYB = 7.0, 510, 158   # edge-on panel


def fa(x, y):
    """Face-on panel: kpc (x to the right, y up) -> pixels."""
    return round(CXA + SA * x), round(CYA - SA * y)


def fb(x, z):
    """Edge-on panel: kpc (x along the disk, z above it) -> pixels."""
    return round(CXB + SB * x), round(CYB - SB * z)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# ---------- face-on ----------
cx, cy = fa(0, 0)
out.append(f'<circle cx="{cx}" cy="{cy}" r="{round(SA * R_DISK)}" fill="{BLUE}" fill-opacity="0.10" '
           f'stroke="{BLUE}"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="{round(SA * R0)}" fill="none" stroke="{INK}" '
           f'stroke-dasharray="5 4"/>')
# bar: its near end lies at positive longitude (to the left of the Sun-centre line)
a = (90 - BAR_ANGLE) * pi / 180   # direction of the far end, measured from +x
x1, y1 = fa(BAR_HALF * cos(a), BAR_HALF * sin(a))
x2, y2 = fa(-BAR_HALF * cos(a), -BAR_HALF * sin(a))
out.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{OCHRE}" stroke-width="9" stroke-linecap="round"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="2" fill="{INK}"/>')
# Sun and longitude directions
sx, sy = fa(0, -R0)
L = 30
out.append(f'<path d="M{sx} {sy - 7}V{sy - L}M{sx - 7} {sy}H{sx - L}M{sx + 7} {sy}H{sx + L}'
           f'M{sx} {sy + 7}V{sy + L}" stroke="{INK}"/>')
out.append(f'<circle cx="{sx}" cy="{sy}" r="5" fill="{RED}"/>')
# rotation arrow (clockwise seen from the north galactic pole): short arc on the Sun's orbit
arc = [fa(R0 * cos(t * pi / 180), R0 * sin(t * pi / 180)) for t in range(40, 9, -3)]
out.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in arc) +
           f'" fill="none" stroke="{RED}" stroke-width="2"/>')
ax, ay = arc[-1]
out.append(f'<polygon points="{ax + 2},{ay + 9} {ax - 5},{ay - 2} {ax + 6},{ay - 3}" fill="{RED}"/>')
# scale bar
bx, by = 20, 318
out.append(f'<path d="M{bx} {by}h{round(5 * SA)}M{bx} {by - 4}v8M{bx + round(5 * SA)} {by - 4}v8" '
           f'stroke="{INK}"/>')

# ---------- edge-on ----------
ex, ey = fb(0, 0)
qx, qy = fb(-R0, 0)
dy = ey + 26
out.append(f'<circle cx="{ex}" cy="{ey}" r="{round(SB * R_HALO)}" fill="none" stroke="{GREEN}" '
           f'stroke-dasharray="2 4"/>')
random.seed(7)
n = 0
while n < 60:
    r = R_HALO * random.random() ** 2.2 + 0.8        # concentrated towards the centre
    u, ph = 2 * random.random() - 1, 2 * pi * random.random()
    x, z = r * (1 - u * u) ** 0.5 * cos(ph), r * u   # projection of an isotropic direction
    px, pz = fb(x, z)
    if CXB - 100 < px < CXB + 60 and CYB + 18 < pz < CYB + 50:
        continue                                     # keep the R0 label readable
    out.append(f'<circle cx="{px}" cy="{pz}" r="2" fill="{GREEN}"/>')
    n += 1
half = round(SB * R_DISK)
thick = max(2, round(2 * SB * H_THIN))
out.append(f'<rect x="{ex - half}" y="{ey - thick // 2}" width="{2 * half}" height="{thick}" '
           f'rx="2" fill="{BLUE}"/>')
out.append(f'<ellipse cx="{ex}" cy="{ey}" rx="{round(SB * R_BULGE * 1.4)}" ry="{round(SB * R_BULGE)}" '
           f'fill="{OCHRE}"/>')
qx, qy = fb(-R0, 0)
out.append(f'<circle cx="{qx}" cy="{qy}" r="4" fill="{RED}"/>')
# R0 dimension line below the disk
dy = ey + 26
out.append(f'<path d="M{qx} {dy}H{ex}M{qx} {dy - 4}v8M{ex} {dy - 4}v8" stroke="{INK}"/>')
out.append(f'<path d="M{ex + 190 - round(5 * SB) - 40} 318h{round(5 * SB)}m0 -4v8m-{round(5 * SB)} -8v8" '
           f'stroke="{INK}"/>')

# ---------- text ----------
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CXA}" y="14">face-on, from the north galactic pole</text>')
out.append(f'<text x="{CXB}" y="14">edge-on</text>')
out.append(f'<text x="{sx}" y="{sy - L - 4}">0°</text>')
out.append(f'<text x="{sx}" y="{sy + L + 13}">180°</text>')
out.append(f'<text x="{bx + round(2.5 * SA)}" y="{by - 8}">5 kpc</text>')
out.append(f'<text x="{ex + 190 - 40 - round(2.5 * SB)}" y="310">5 kpc</text>')
out.append("</g>")
out.append(f'<text x="{qx - 8}" y="{dy + 18}">{it("R")}₀ ≈ {R0:g} kpc</text>')
out.append(f'<text x="{sx - L - 4}" y="{sy + 4}" text-anchor="end">l = 90°</text>')
out.append(f'<text x="{sx + L + 4}" y="{sy + 4}">270°</text>')
out.append(f'<text x="{sx + 9}" y="{sy + 18}" fill="{RED}">Sun</text>')
out.append(f'<text x="{cx - 44}" y="{cy - 14}" fill="{OCHRE}">bar</text>')
out.append(f'<text x="{cx}" y="{cy - 92}" text-anchor="middle" fill="{BLUE}">disk</text>')
out.append(f'<text x="{arc[0][0] + 6}" y="{arc[0][1] - 6}" fill="{RED}">rotation</text>')
out.append(f'<text x="{qx - 4}" y="{qy - 9}" text-anchor="middle" fill="{RED}">Sun</text>')
out.append(f'<text x="{ex + 16}" y="{ey - 16}" fill="{OCHRE}">bulge</text>')
out.append(f'<text x="{ex + half - 34}" y="{ey - 8}" fill="{BLUE}">thin disk</text>')
out.append(f'<text x="345" y="312" fill="{GREEN}">halo with</text>')
out.append(f'<text x="345" y="327" fill="{GREEN}">globular clusters</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
