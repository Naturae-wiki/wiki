"""Conventional cells of the 14 Bravais lattices in three dimensions.

Each cell is built from its lattice parameters (lengths a, b, c and angles alpha, beta, gamma) and
drawn in one oblique projection. Dots are corner points, squares the extra centring points.
Used by content/condensed-matter-physics/crystal-structure/bravais-lattices.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/crystal-structure/fourteen-bravais-lattices.py
"""
from itertools import product
from math import cos, radians, sin, sqrt
from pathlib import Path

INK, RED = "#2b2724", "#8C3B2E"  # as in figures/naturae.py
W, H = 680, 470
PX = 66                       # pixels per unit length
SX, SZ = 0.40, 0.28           # oblique projection: how far the x axis leans left and down
EYE = (1.0, SX, SZ)           # direction towards the viewer in that projection

P, S, I = [], [(.5, .5, 0), (.5, .5, 1)], [(.5, .5, .5)]
F = S + [(.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
ORT, TET, CUB = (.8, 1.0, 1.25, 90, 90, 90), (.85, .85, 1.25, 90, 90, 90), (1, 1, 1, 90, 90, 90)
MON = (.85, 1.0, 1.15, 90, 108, 90)
CELLS = [("aP", "triclinic P", (.85, .95, 1.15, 75, 82, 108), P), ("mP", "monoclinic P", MON, P),
         ("mS", "monoclinic C", MON, S), ("oP", "orthorhombic P", ORT, P),
         ("oS", "orthorhombic C", ORT, S), ("oI", "orthorhombic I", ORT, I),
         ("oF", "orthorhombic F", ORT, F), ("tP", "tetragonal P", TET, P),
         ("tI", "tetragonal I", TET, I), ("hR", "rhombohedral R", (1, 1, 1, 72, 72, 72), P),
         ("hP", "hexagonal P", (1, 1, 1.15, 90, 90, 120), P), ("cP", "cubic P", CUB, P),
         ("cI", "cubic I", CUB, I), ("cF", "cubic F", CUB, F)]


def vectors(a, b, c, al, be, ga):
    """Cell vectors with b along y, a in the xy plane (towards the viewer) and c upwards."""
    ca, cb, cg, sg = cos(radians(al)), cos(radians(be)), cos(radians(ga)), sin(radians(ga))
    cx = (cb - ca * cg) / sg
    return ((a * sg, a * cg, 0), (0, b, 0), (c * cx, c * ca, c * sqrt(1 - ca * ca - cx * cx)))


def trigonal(al):
    """Rhombohedral cell: three equal edges at mutual angle al around a vertical threefold axis."""
    st = 2 / sqrt(3) * sin(radians(al) / 2)
    e = 0.78  # edge length
    return tuple((e * st * cos(radians(p)), e * st * sin(radians(p)), e * sqrt(1 - st * st))
                 for p in (-20, 100, 220))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def flat(f, vec):
    """Fractional coordinates -> pixels, before centring the cell in its box."""
    x, y, z = (sum(f[i] * vec[i][k] for i in range(3)) for k in range(3))
    return PX * (y - SX * x), PX * (SZ * x - z)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'text-anchor="middle">']
for n, (symbol, name, par, extra) in enumerate(CELLS):
    vec = trigonal(par[3]) if symbol == "hR" else vectors(*par)
    corners = list(product((0, 1), repeat=3))
    pts = [flat(f, vec) for f in corners]
    x0 = 72 + 134 * (n % 5) - (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
    y0 = 66 + 155 * (n // 5) - (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2

    def at(f):
        x, y = flat(f, vec)
        return f"{x0 + x:.0f} {y0 + y:.0f}"

    # The hidden corner lies on the three faces turned away from the viewer.
    normals = [cross(vec[1], vec[2]), cross(vec[2], vec[0]), cross(vec[0], vec[1])]
    hidden = tuple(0 if sum(p * q for p, q in zip(m, EYE)) > 0 else 1 for m in normals)
    solid = dashed = ""
    for f, i in product(corners, range(3)):
        if f[i] == 0:
            g = tuple(1 if j == i else f[j] for j in range(3))
            if hidden in (f, g):
                dashed += f"M{at(f)}L{at(g)}"
            else:
                solid += f"M{at(f)}L{at(g)}"
    out.append(f'<path d="{solid}" fill="none" stroke="{INK}"/>'
               f'<path d="{dashed}" fill="none" stroke="{INK}" stroke-dasharray="3 3"/>')
    out.append(f'<path d="{"".join(f"M{at(f)}h0" for f in corners)}" stroke="{INK}" '
               f'stroke-width="8" stroke-linecap="round"/>')
    if extra:
        out.append(f'<path d="{"".join(f"M{at(f)}m-4.5 0h9" for f in extra)}" stroke="{RED}" '
                   f'stroke-width="9"/>')
    y = 142 + 155 * (n // 5)
    out.append(f'<text x="{72 + 134 * (n % 5)}" y="{y}">{name} ({symbol})</text>')
x, y = 72 + 134 * 4 - 56, 350
out.append(f'<path d="M{x} {y}h0" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
           f'<path d="M{x - 4.5} {y + 28}h9" stroke="{RED}" stroke-width="9"/>'
           f'<path d="M{x - 6} {y + 56}h14" stroke="{INK}" stroke-dasharray="3 3"/>'
           f'<g text-anchor="start"><text x="{x + 14}" y="{y + 4}">corner point</text>'
           f'<text x="{x + 14}" y="{y + 32}">centring point</text>'
           f'<text x="{x + 14}" y="{y + 60}">hidden edge</text></g>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
