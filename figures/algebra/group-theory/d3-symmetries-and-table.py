"""The dihedral group D3: the symmetries of an equilateral triangle and its multiplication table.

Left: vertices 1, 2, 3 counterclockwise; r is the rotation by 120 degrees counterclockwise, and
the three mirror lines are those of s (through vertex 1), sr (through vertex 2) and sr^2
(through vertex 3), where sr means "first r, then s". Right: the Cayley table, entry in row a and
column b equal to ab, computed here by composing permutations of the vertices. Products that are
rotations are shaded, products that are reflections are left white.
Used by content/algebra/group-theory/finite-groups.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/d3-symmetries-and-table.py
"""
from math import cos, sin, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 320
N = 3


def comp(g, h):
    """The permutation 'first h, then g' (vertices numbered 0, 1, 2)."""
    return tuple(g[h[i]] for i in range(N))


E = tuple(range(N))
R = tuple((i + 1) % N for i in range(N))      # vertex i -> i + 1: counterclockwise turn
S = tuple((-i) % N for i in range(N))         # fixes vertex 0
R2 = comp(R, R)
ELEMS = {"e": E, "r": R, "r²": R2, "s": S, "sr": comp(S, R), "sr²": comp(S, R2)}
NAME = {v: k for k, v in ELEMS.items()}
ROT = {E, R, R2}

# --- left: triangle with mirror lines ---
CX, CY, RAD = 150, 175, 105


def vert(i, r=RAD):
    a = pi / 2 + 2 * pi * i / N            # vertex 0 at the top, then counterclockwise
    return round(CX + r * cos(a)), round(CY - r * sin(a))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
pts = " ".join(f"{x},{y}" for x, y in (vert(i) for i in range(N)))
out.append(f'<polygon points="{pts}" fill="{OCHRE}" fill-opacity="0.15" stroke="{INK}" stroke-width="2"/>')
mirror_style = [(RED, ""), (BLUE, "8 4"), (GREEN, "2 4")]
for name, perm in (("s", ELEMS["s"]), ("sr", ELEMS["sr"]), ("sr²", ELEMS["sr²"])):
    fixed = next(i for i in range(N) if perm[i] == i)
    c, dash = mirror_style[fixed]
    x0, y0 = vert(fixed, RAD + 22)
    x1, y1 = vert(fixed, -0.75 * RAD)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{c}" stroke-width="2"{d}/>')
    lx, ly = vert(fixed, -0.75 * RAD - 16)
    out.append(f'<text x="{lx}" y="{ly + 5}" text-anchor="middle" fill="{c}">{name}</text>')
for i in range(N):
    x, y = vert(i, RAD + 14)
    dx = -16 if i == 1 else (16 if i == 2 else 14)
    out.append(f'<text x="{x + dx}" y="{y + 5}" text-anchor="middle" font-weight="bold">{i + 1}</text>')
# rotation arrow r: arc counterclockwise near the centre
a0, a1, rr = pi / 6, pi / 6 + 2 * pi / 3, 34
p0 = (round(CX + rr * cos(a0)), round(CY - rr * sin(a0)))
p1 = (round(CX + rr * cos(a1)), round(CY - rr * sin(a1)))
out.append(f'<path d="M{p0[0]} {p0[1]}A{rr} {rr} 0 0 0 {p1[0]} {p1[1]}" fill="none" stroke="{INK}" '
           f'stroke-width="1.5"/>')
out.append(f'<path d="M{p1[0]} {p1[1]}l9 -3l-3 9z" fill="{INK}"/>')
out.append(f'<text x="{CX}" y="{CY - 40}" text-anchor="middle">r</text>')

# --- right: Cayley table ---
names = list(ELEMS)
X0, Y0, C = 380, 50, 40
out.append(f'<text x="{X0 + 3 * C}" y="{Y0 - 26}" text-anchor="middle">row a, column b: ab</text>')
for j, b in enumerate(names):
    out.append(f'<text x="{X0 + j * C + C // 2}" y="{Y0 - 8}" text-anchor="middle" '
               f'font-weight="bold">{b}</text>')
    out.append(f'<text x="{X0 - 16}" y="{Y0 + j * C + C // 2 + 5}" text-anchor="middle" '
               f'font-weight="bold">{b}</text>')
for i, a in enumerate(names):
    for j, b in enumerate(names):
        p = comp(ELEMS[a], ELEMS[b])
        fill = f'fill="{BLUE}" fill-opacity="0.2"' if p in ROT else 'fill="none"'
        out.append(f'<rect x="{X0 + j * C}" y="{Y0 + i * C}" width="{C}" height="{C}" {fill} '
                   f'stroke="{INK}" stroke-opacity="0.6"/>')
        out.append(f'<text x="{X0 + j * C + C // 2}" y="{Y0 + i * C + C // 2 + 5}" '
                   f'text-anchor="middle">{NAME[p]}</text>')
out.append(f'<path d="M{X0 + 3 * C} {Y0}V{Y0 + 6 * C}M{X0} {Y0 + 3 * C}H{X0 + 6 * C}" '
           f'stroke="{INK}" stroke-width="2"/>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
