"""Edge dislocation in a square lattice, and slip by the passage of a dislocation.

Left: atoms displaced by the isotropic elastic field of an edge dislocation (Poisson's ratio 0.3)
with a Burgers circuit that fails to close by one step. Right: a block before, during and after
the passage of a dislocation; the upper half is displaced by a smooth step (arctangent)
while the lower half is kept fixed.
Used by content/continuum-mechanics/stress-and-constitutive-laws/dislocations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import atan, atan2, log, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 370
NU, S = .3, 38       # Poisson's ratio; pixels per lattice step on the left


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y, x1, color, w=2.4):
    """Horizontal arrow from x0 to x1 (pixels)."""
    d = 1 if x1 > x0 else -1
    return (f'<path d="M{x0:.1f} {y:.1f}H{x1:.1f}M{x1 - 7 * d:.1f} {y - 4:.1f}L{x1:.1f} {y:.1f}L{x1 - 7 * d:.1f} {y + 4:.1f}" '
            f'stroke="{color}" stroke-width="{w}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']


# --- Left: lattice around the line ---
def atom(i, j):
    """Pixel position of the atom of column i and row j (rows at half-integer heights)."""
    x, y = i - .25, j + .5
    r2 = x * x + y * y
    ux = (atan2(y, x) + x * y / (2 * (1 - NU) * r2)) / (2 * pi)
    uy = -((1 - 2 * NU) / (4 * (1 - NU)) * log(r2) + (x * x - y * y) / (4 * (1 - NU) * r2)) / (2 * pi)
    return 172 + S * (x + ux), 186 - S * (y + uy)


ROWS = range(-4, 4)


def columns(j):
    return range(-4, 5) if j >= 0 else range(-3, 5)


bonds = ""
for j in ROWS:
    bonds += "M" + "L".join("%.1f %.1f" % atom(i, j) for i in columns(j))
for i in range(-4, 5):
    bonds += "M" + "L".join("%.1f %.1f" % atom(i, j) for j in range(0, 4))
for i in range(-3, 5):
    bonds += "M" + "L".join("%.1f %.1f" % atom(i, j) for j in range(-4, 0))
    if i != 0 and i != 1:
        k = i if i > 0 else i - 1       # left of the line the columns are shifted by one step
        bonds += "M%.1f %.1fL%.1f %.1f" % (*atom(i, -1), *atom(k, 0))
bonds += "M%.1f %.1fL%.1f %.1f" % (*atom(1, -1), *atom(1, 0))
bonds += "M%.1f %.1fL%.1f %.1f" % (*atom(0, -1), *atom(-1, 0))
out.append(f'<path d="{bonds}" stroke="{INK}" stroke-width=".8" stroke-opacity=".55"/>')
half = [atom(0, j) for j in range(0, 4)]
out.append('<path d="M' + "L".join("%.1f %.1f" % p for p in half) + f'" stroke="{BLUE}" stroke-width="4"/>')
circuit = ([atom(i, 2) for i in range(-2, 4)] + [atom(3, j) for j in range(1, -4, -1)]
           + [atom(i, -3) for i in range(2, -3, -1)] + [atom(-2, j) for j in (-2, -1)]
           + [atom(-3, j) for j in (0, 1, 2)])
out.append('<path d="M' + "L".join("%.1f %.1f" % p for p in circuit)
           + f'" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 3"/>')
for j in ROWS:
    for i in columns(j):
        x, y = atom(i, j)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{BLUE if i == 0 and j >= 0 else INK}"/>')
(x0, y0), (x1, _) = circuit[-1], circuit[0]
out.append(arrow(x0 + 4, y0, x1 - 5, GREEN, 4))
out.append(text((x0 + x1) / 2, y0 - 9, "b", GREEN, extra=' font-weight="bold"'))
cx, cy = 172, 188
out.append(f'<path d="M{cx - 9} {cy + 7}h18M{cx} {cy + 7}v-15" stroke="{RED}" stroke-width="3"/>')
out.append(text(172, 20, "Edge dislocation"))
out.append(text(172, 356, "extra half-plane above the line", BLUE))

# --- Right: three stages of slip ---
P = 26               # pixels per lattice step


def stage(top, core, label):
    """Two rows above and two below the slip plane; core = position of the line, in steps."""
    out.append(text(500, top - 14, label))
    for j in range(4):
        up = j < 2
        pts = []
        for i in range(8):
            slip = .5 - atan((i - core) / .8) / pi          # 1 behind the line, 0 ahead of it
            pts.append((405 + P * (i + (slip if up else 0)), top + j * P))
        out.append('<path d="M' + "L".join("%.1f %.1f" % p for p in pts) + f'" stroke="{INK}" stroke-opacity=".55"/>')
        for x, y in pts:
            out.append(f'<circle cx="{x:.1f}" cy="{y}" r="4.5" fill="{BLUE if up else INK}"/>')
    ym = top + 1.5 * P
    out.append(f'<path d="M388 {ym}H624" stroke="{INK}" stroke-dasharray="2 4"/>')
    out.append(arrow(362, top + P / 2, 390, GREEN) + arrow(644, top + 2.5 * P, 616, GREEN))
    if 0 < core < 7:
        x = 405 + P * (core + .5)
        out.append(f'<path d="M{x - 8:.1f} {ym + 5}h16M{x:.1f} {ym + 5}v-13" stroke="{RED}" stroke-width="3"/>')


out.append(text(500, 20, "Slip, one step"))
stage(62, -60, "before")
stage(174, 3, "during")
stage(286, 60, "after")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
