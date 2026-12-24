"""The uranium-238 decay series on a chart of mass number against atomic number.

An alpha decay moves two places left and four mass units down, a beta-minus decay one place right.
Branches below 0.2 % are left out.
Used by content/nuclear-physics/decays/decay-chains.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/decays/uranium-238-series.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
EL = {82: "Pb", 83: "Bi", 84: "Po", 86: "Rn", 88: "Ra", 90: "Th", 91: "Pa", 92: "U"}
SERIES = [(92, 238, "4.46 Gy"), (90, 234, "24.1 d"), (91, 234, "1.16 min"), (92, 234, "246 ky"),
          (90, 230, "75.4 ky"), (88, 226, "1600 y"), (86, 222, "3.82 d"), (84, 218, "3.10 min"),
          (82, 214, "27.1 min"), (83, 214, "19.9 min"), (84, 214, "164 μs"), (82, 210, "22.2 y"),
          (83, 210, "5.01 d"), (84, 210, "138 d"), (82, 206, "stable")]
W, H, BW, BH = 700, 452, 50, 30
X = lambda z: 78 + (z - 82) * 59
Y = lambda a: 28 + (238 - a) / 4 * 45
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">',
     f'<path d="M40 8V{Y(206) + 24}H{W - 8}" fill="none" stroke="{INK}"/>']
for (z, a, _), (z2, a2, _) in zip(SERIES, SERIES[1:]):
    if a2 < a:
        x1, y1, x2, y2 = X(z) - 19, Y(a) + 15, X(z2) + 21, Y(a2) - 17
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        o.append(f'<path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="{RED}" stroke-width="2"/>'
                 f'<path d="M{x2 + 3 * ux:.1f} {y2 + 3 * uy:.1f}L{x2 - 7 * ux + 4 * uy:.1f} {y2 - 7 * uy - 4 * ux:.1f}'
                 f'L{x2 - 7 * ux - 4 * uy:.1f} {y2 - 7 * uy + 4 * ux:.1f}Z" fill="{RED}"/>')
    else:
        x, y = X(z2) - BW / 2, Y(a)
        o.append(f'<path d="M{x - 9:.0f} {y:.0f}h4" stroke="{BLUE}" stroke-width="2"/>'
                 f'<path d="M{x:.0f} {y:.0f}l-6 -4v8z" fill="{BLUE}"/>')
for z, a, t in SERIES:
    fill = "#e9e4da" if t == "stable" else "white"
    o.append(f'<rect x="{X(z) - BW / 2:.0f}" y="{Y(a) - BH / 2:.0f}" width="{BW}" height="{BH}" rx="3" '
             f'fill="{fill}" stroke="{INK}"/><text x="{X(z)}" y="{Y(a) - 2:.0f}">{EL[z]}</text>'
             f'<text x="{X(z)}" y="{Y(a) + 11:.0f}" font-size="9.500">{t}</text>')
for a in range(206, 239, 4):
    o.append(f'<text x="22" y="{Y(a) + 4:.0f}">{a}</text>')
for z in range(82, 93):
    o.append(f'<text x="{X(z)}" y="{Y(206) + 41:.0f}">{z}</text>')
o.append(f'<text x="{X(87)}" y="{H - 4}">atomic number Z</text>'
         f'<text x="50" y="16" text-anchor="start">mass number A</text>')
x, y = X(88), Y(212)
o.append(f'<path d="M{x + 35} {y - 11}l-35 22" stroke="{RED}" stroke-width="2"/>'
         f'<path d="M{x - 4} {y + 13.5}l5 -8l4.500 7z" fill="{RED}"/>'
         f'<text x="{x + 46}" y="{y + 4}" text-anchor="start">alpha decay: Z − 2,'
         f' A − 4</text>'
         f'<path d="M{x} {y + 34}h28" stroke="{BLUE}" stroke-width="2"/><path d="M{x + 35} {y + 34}l-8 -4v8z" fill="{BLUE}"/>'
         f'<text x="{x + 46}" y="{y + 38}" text-anchor="start">beta decay: Z + 1</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
