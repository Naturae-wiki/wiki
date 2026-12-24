"""Grating spectrometer and the Balmer lines measured with it.

Left: schematic top view with the telescope at +D and -D, D = 23.2 degrees (red hydrogen line).
Right: inverse vacuum wavelength against 1/4 - 1/n^2 for the readings of the worked example.
Used by content/experimental-methods/modern-physics-laboratory/spectroscopy-experiments.md.
Writes a small hand-built SVG next to this script.
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 320
D_NM, N_AIR = 1e6 / 600, 1.000277
DATA = [(3, 23 + 12 / 60, RED, "Hα"), (4, 16 + 57 / 60, GREEN, "Hβ"), (5, 15 + 6 / 60, BLUE, "Hγ")]

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
GX, GY = 188, 160
lens = lambda x, y, h: f"M{x} {y - h}Q{x + 7} {y} {x} {y + h}Q{x - 7} {y} {x} {y - h}"
o.append(f'<circle cx="24" cy="{GY}" r="11" fill="none" stroke="{RED}" stroke-width="2"/>'
         f'<path d="M50 {GY - 22}v19M50 {GY + 3}v19" stroke="{INK}" stroke-width="3"/>'
         f'<path d="{lens(120, GY, 24)}" fill="#dfe7ec" stroke="{INK}"/>'
         f'<path d="M50 {GY}L120 {GY - 14}H{GX}M50 {GY}L120 {GY + 14}H{GX}" fill="none" stroke="{RED}"/>'
         f'<path d="M{GX} {GY - 26}V{GY + 26}" stroke="{INK}" stroke-width="4" stroke-dasharray="3 2"/>'
         f'<path d="M{GX} {GY}H345" stroke="{INK}" stroke-dasharray="6 4"/>')
a = radians(DATA[0][1])
for s in (1, -1):                                   # telescope above (+) and below (-)
    c, q = cos(a), -s * sin(a)
    P = lambda r, t: (GX + r * c - t * q, GY + r * q + t * c)
    for t in (-10, 10):                             # beam edges, focused at r = 158
        x0, y0 = GX, GY + t / c
        x1, y1 = P(108, t)
        x2, y2 = P(158, 0)
        o.append(f'<path d="M{x0} {y0:.1f}L{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{RED}"/>')
    corners = " ".join("{:.1f},{:.1f}".format(*P(r, t)) for r, t in
                       ((99, -17), (168, -17), (168, 17), (99, 17)))
    dash = "" if s > 0 else ' stroke-dasharray="5 3"'
    o.append(f'<polygon points="{corners}" fill="none" stroke="{INK}" stroke-width="1.6"{dash}/>')
    e = [P(108, t) for t in (-15, 15)]
    o.append(f'<path d="M{e[0][0]:.1f} {e[0][1]:.1f}L{e[1][0]:.1f} {e[1][1]:.1f}" '
             f'stroke="{INK}" stroke-width="3"/>')
r = 66
o.append(f'<path d="M{GX + r} {GY}A{r} {r} 0 0 0 {GX + r * cos(a):.1f} {GY - r * sin(a):.1f}'
         f'M{GX + r} {GY}A{r} {r} 0 0 1 {GX + r * cos(a):.1f} {GY + r * sin(a):.1f}" '
         f'fill="none" stroke="{INK}"/>'
         f'<text x="{GX + 72}" y="{GY - 7}">D</text><text x="{GX + 72}" y="{GY + 18}">D</text>'
         f'<text x="{GX}" y="{GY - 34}" text-anchor="middle">G</text>'
         f'<text x="120" y="{GY - 32}" text-anchor="middle">L1</text>'
         f'<text x="50" y="{GY - 30}" text-anchor="middle">slit</text>'
         f'<text x="24" y="{GY + 30}" text-anchor="middle">lamp</text>'
         f'<text x="262" y="56" text-anchor="middle">telescope, position 1</text>'
         f'<text x="262" y="276" text-anchor="middle">telescope, position 2</text>'
         f'<text x="318" y="{GY - 7}" text-anchor="middle">direct</text>')

X = lambda b: 420 + 215 * b / 0.24
Y = lambda k: 262 - 222 * k / 2.6                    # k in inverse micrometres
o.append(f'<path d="M420 40V262H640' + "".join(f"M420 {Y(k):.1f}h-4" for k in (0, 1, 2))
         + "".join(f"M{X(b):.1f} 262v4" for b in (0, .1, .2)) + f'" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{X(0)} {Y(0)}L{X(.232):.1f} {Y(10.966 * .232):.1f}" stroke="{INK}" '
         'stroke-dasharray="6 4"/>')
for n, deg, col, name in DATA:
    lam = D_NM * sin(radians(deg)) * N_AIR
    b, k = 0.25 - 1 / n ** 2, 1000 / lam
    x, y = X(b), Y(k)
    shape = {3: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}"/>',
             4: f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{col}"/>',
             5: f'<path d="M{x:.1f} {y - 6:.1f}l6 10h-12z" fill="{col}"/>'}[n]
    o.append(shape + f'<text x="{x - 12:.1f}" y="{y - 5:.1f}" fill="{col}" text-anchor="end">'
             f'{name}, n = {n}</text>')
o.append('<g text-anchor="middle">' + "".join(f'<text x="{X(b):.1f}" y="281">{b:g}</text>' for b in (0, .1, .2))
         + "".join(f'<text x="406" y="{Y(k) + 5:.1f}">{k}</text>' for k in (0, 1, 2))
         + '<text x="530" y="306">1/4 − 1/n²</text>'
         '<text transform="translate(388 150) rotate(-90)">1/λ in 1/µm</text>'
         f'<text x="{X(.17):.0f}" y="{Y(.75):.0f}">slope: Rydberg</text>'
         f'<text x="{X(.17):.0f}" y="{Y(.75) + 17:.0f}">constant</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
