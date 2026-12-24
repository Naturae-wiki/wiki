"""Off-axis hologram: recording, reconstruction and the spectrum of the light that leaves it.

Top: rays of the object wave and of an oblique plane reference wave on the plate, then the three
beams that leave the developed plate lit by the reference alone; every outgoing slope follows from
the transverse frequency of its term (object, reference, twice reference minus object).
Bottom: mean spatial spectrum of the outgoing light for a diffuse object with a flat spectrum of
half-width B, with the reference at the smallest frequency, 3B, that separates all the terms.
Used by content/optics/fourier-optics/holography.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/fourier-optics/hologram-recording-and-reconstruction.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 420
YA, DIST, YO = 150, 130, 35     # axis row; distance and height of the object point from the plate
HITS = (20, -20)                # heights at which the drawn rays meet the plate
SR = 0.208                      # sine of the reference angle
REF, OBJ, CONJ = (f'stroke="{INK}" stroke-dasharray="7 4"', f'stroke="{RED}"',
                  f'stroke="{BLUE}" stroke-dasharray="2 3"')


def slope(s):
    """Slope of a ray whose angle has the sine s."""
    return s / sqrt(1 - s * s)


def ray(x0, y0, x1, y1, style):
    """Arrow from (x0, y0) to (x1, y1); heights measured upwards from the axis."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    p = f"M{x0:.0f} {YA - y0:.1f}L{x1:.0f} {YA - y1:.1f}"
    head = "M" + "L".join(f"{x1 - 8 * ux + s * 3.5 * uy:.1f} {YA - (y1 - 8 * uy - s * 3.5 * ux):.1f}"
                          if s else f"{x1:.0f} {YA - y1:.1f}" for s in (1, 0, -1))
    return f'<path d="{p}" {style}/><path d="{head}" {style.split(" stroke-dash")[0]}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none" stroke-width="1.6">']
for xp in (225, 470):           # the plate, while recording and while reconstructing
    out.append(f'<path d="M{xp} {YA - 62}v124" stroke="{INK}" stroke-width="5" stroke-opacity=".45"/>')
    for y in HITS:
        out.append(ray(xp - 120, y - 120 * slope(SR), xp - 3, y - 3 * slope(SR), REF))
for y in HITS:
    out.append(ray(225 - DIST, YO, 222, y + 3 * (YO - y) / DIST, OBJ))
    m = (y - YO) / DIST
    so = m / sqrt(1 + m * m)    # sine of the object ray at this point of the plate
    xp = 470
    out.append(f'<path d="M{xp - DIST} {YA - YO}L{xp} {YA - y}" stroke="{RED}" stroke-width="1" '
               f'stroke-dasharray="1 4"/>')
    out.append(ray(xp + 3, y, xp + 110, y + 110 * m, OBJ))
    out.append(ray(xp + 3, y, xp + 110, y + 110 * slope(SR), REF))
    out.append(ray(xp + 3, y, xp + 85, y + 85 * slope(2 * SR - so), CONJ))

# --- Spectrum: power against transverse frequency in units of B ---
X0, SX, YB = 130, 52, 380


def fx(u):
    return X0 + SX * u


out.append(f'<path d="M{fx(-1.6):.0f} {YB}H{fx(8):.0f}m-7 -4l7 4l-7 4" stroke="{INK}"/>')
out.append('<path d="' + "".join(f"M{fx(u)} {YB}v5" for u in (0, 1, 3, 5, 6)) + f'" stroke="{INK}"/>')
for c, color, dash in ((0, RED, ""), (6, BLUE, ' stroke-dasharray="2 3"')):
    out.append(f'<path d="M{fx(c - 1)} {YB}v-50h{2 * SX}v50z" fill="{color}" fill-opacity=".15" '
               f'stroke="{color}"{dash}/>')
out.append(f'<path d="M{fx(1)} {YB}L{fx(3)} {YB - 34}L{fx(5)} {YB}z" fill="{INK}" '
           f'fill-opacity=".1" stroke="{INK}" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{fx(3)} {YB}v-72" stroke="{INK}" stroke-width="3"/></g>')
out.append(f'<circle cx="{225 - DIST}" cy="{YA - YO}" r="4.5" fill="{RED}"/>')
out.append(f'<circle cx="{470 - DIST}" cy="{YA - YO}" r="4.5" fill="#fff" stroke="{RED}" '
           'stroke-width="1.5"/>')
out.append('<g text-anchor="middle">')
T = [(160, 20, INK, "1. recording"), (485, 20, INK, "2. reconstruction"),
     (225 - DIST, YA - YO - 14, RED, "object point"), (225, 78, INK, "plate"),
     (470 - DIST, YA - YO - 14, RED, "virtual image"), (456, 78, INK, "hologram"),
     (100, 218, INK, "reference"), (345, 218, INK, "reference"),
     (fx(0), YB - 58, RED, "object wave"), (fx(3), YB - 80, INK, "reference + halo"),
     (fx(6), YB - 58, BLUE, "conjugate wave"),
     (330, 414, INK, "transverse frequency of the light leaving the hologram")]
out += [f'<text x="{x}" y="{y}" fill="{c}">{t}</text>' for x, y, c, t in T]
out += [f'<text x="{fx(u)}" y="{YB + 18}">{"" if u in (0, 1) else u}{"0" if u == 0 else "B"}</text>'
        for u in (0, 1, 3, 5, 6)]
out.append("</g>")
out += [f'<text x="{x}" y="{y}" fill="{c}">{t}</text>' for x, y, c, t in
        ((562, 48, BLUE, "conjugate"), (586, 122, INK, "reference"), (586, 190, RED, "object"),
         (586, 206, RED, "wave"))]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
