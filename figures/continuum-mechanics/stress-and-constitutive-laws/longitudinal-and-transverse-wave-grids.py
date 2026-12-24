"""Grids of material lines crossed by a longitudinal and by a transverse plane harmonic wave.

Both waves travel to the right with the same wavelength. The displacement is A sin(kx), along the
direction of travel in the upper grid and across it in the lower one (amplitude exaggerated).
Used by content/continuum-mechanics/stress-and-constitutive-laws/elastic-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/longitudinal-and-transverse-wave-grids.py
"""
from math import pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 390
X0, STEP, NX, NY, LAM = 40, 14, 40, 5, 224  # grid origin, cell (px), cells per side, wavelength
A = 20.0


def u(x):
    return A * sin(2 * pi * x / LAM)


def point(i, j, top, longitudinal):
    x, y = i * STEP, j * STEP
    d = u(x)
    return (X0 + x + d, top + y) if longitudinal else (X0 + x, top + y - d)


def line(pts):
    return "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts)


def head(x, y, dx, dy, c):
    return (f'<path d="M{x + 9 * dx} {y + 9 * dy}L{x - 5 * dy} {y - 5 * dx}L{x + 5 * dy} {y + 5 * dx}z" '
            f'fill="{c}"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for top, lon in ((54, True), (248, False)):
    d = "".join(line([point(i, j, top, lon) for j in (0, NY)]) for i in range(NX + 1))
    if lon:
        d += "".join(line([point(i, j, top, lon) for i in (0, NX)]) for j in range(NY + 1))
    else:
        d += "".join(line([point(i, j, top, lon) for i in range(NX + 1)]) for j in range(NY + 1))
    o.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="1.1"/>')
o.append(f'<text x="{X0}" y="24">longitudinal (P): matter moves along the direction of travel</text>'
         f'<text x="{X0}" y="212">transverse (S): matter moves across the direction of travel</text>')
# direction of travel, and the two-headed arrows of the motion of the matter
for y in (20, 208):
    o.append(f'<path d="M560 {y}h52" stroke="{INK}" stroke-width="2"/>' + head(611, y, 1, 0, INK))
o.append(f'<path d="M618 89h22" stroke="{RED}" stroke-width="2.4"/>' + head(640, 89, 1, 0, RED)
         + head(618, 89, -1, 0, RED))
o.append(f'<path d="M628 270v26" stroke="{RED}" stroke-width="2.4"/>' + head(628, 296, 0, 1, RED)
         + head(628, 270, 0, -1, RED))
# compressions: u = 0 with negative slope, at half a wavelength plus whole wavelengths
c1, c2 = X0 + LAM / 2, X0 + 3 * LAM / 2
o.append(f'<g text-anchor="middle"><text x="{c1:.0f}" y="144">compressed</text>'
         f'<text x="{X0 + LAM:.0f}" y="144">stretched</text><text x="{c2:.0f}" y="144">compressed</text></g>')
o.append(f'<path d="M{c1:.0f} 164H{c2:.0f}M{c1:.0f} 159v10M{c2:.0f} 159v10" stroke="{INK}"/>'
         f'<text x="{X0 + LAM:.0f}" y="181" text-anchor="middle">one wavelength</text>')
o.append(f'<text x="{X0}" y="372">red: motion of the matter; black: travel of the wave</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
