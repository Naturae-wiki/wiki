"""Two reflections make a rotation, computed with the Clifford product of Pauli matrices.

In Cl(3,0), represented by the Pauli matrices, the reflection of a vector v in the plane
perpendicular to the unit vector m is v -> -m v m. Here m = e1, n is at 30 degrees and v at
70 degrees in the e1 e2 plane. The script computes v1 = -m v m and v2 = -n v1 n with 2 x 2
matrices and draws the mirrors and the three vectors: v2 is v turned by 60 degrees, twice the
angle between m and n.
Used by content/algebra/lie-groups-and-lie-algebras/clifford-algebras.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/clifford-two-reflections.py
"""
from math import atan2, cos, degrees, radians, sin
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
SIGMA = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]


def vec(a):
    """Vector (a1, a2, a3) -> element a . sigma of the Clifford algebra."""
    return sum(a[i] * SIGMA[i] for i in range(3))


def comps(M):
    """Vector part of a Clifford element: components along sigma_1, sigma_2, sigma_3."""
    return np.array([np.real(np.trace(M @ s)) / 2 for s in SIGMA])


def reflect(v, m):
    """Reflection of v in the plane perpendicular to the unit vector m: -m v m."""
    return comps(-vec(m) @ vec(v) @ vec(m))


def unit(deg):
    return np.array([cos(radians(deg)), sin(radians(deg)), 0.0])


M_DEG, N_DEG, V_DEG = 0, 30, 70
m, n, v = unit(M_DEG), unit(N_DEG), unit(V_DEG)
v1 = reflect(v, m)
v2 = reflect(v1, n)
ang = [degrees(atan2(x[1], x[0])) for x in (v, v1, v2)]   # 70, 110, 130

W, H = 520, 330
CX, CY, L = 260, 270, 200      # origin in pixels, length of the unit vectors in pixels


def px(x, y, s=L):
    return round(CX + s * x), round(CY - s * y)


def arrow(vv, color, dash, width=3):
    x, y = px(vv[0], vv[1])
    a = atan2(vv[1], vv[0])
    h1 = (round(x - 14 * cos(a - 0.35)), round(y + 14 * sin(a - 0.35)))
    h2 = (round(x - 14 * cos(a + 0.35)), round(y + 14 * sin(a + 0.35)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{CX} {CY}L{x} {y}" stroke="{color}" stroke-width="{width}"{d} fill="none"/>'
            f'<polygon points="{x},{y} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# mirrors: the line perpendicular to each normal, drawn through the origin
for nd, lab in [(M_DEG, "mirror ⊥ m"), (N_DEG, "mirror ⊥ n")]:
    md = nd + 90
    a = px(cos(radians(md)), sin(radians(md)), 1.2 * L)
    out.append(f'<path d="M{CX} {CY}L{a[0]} {a[1]}" stroke="{INK}" stroke-width="1.5" '
               f'stroke-dasharray="6 4" fill="none"/>')
    t = px(cos(radians(md)), sin(radians(md)), 1.22 * L)
    out.append(f'<text x="{t[0] + (6 if nd == 0 else -96)}" y="{t[1] + 4}">{lab}</text>')
# baseline and normals
out.append(f'<path d="M{CX - 230} {CY}H{CX + 230}" stroke="{INK}" stroke-width="1" '
           f'stroke-dasharray="2 3" fill="none"/>')
for nn, lab, dx, dy in [(m, "m", 6, 16), (n, "n", 6, 14)]:
    out.append(arrow(nn * 0.45, OCHRE, "", 2))
    x, y = px(nn[0] * 0.45, nn[1] * 0.45)
    out.append(f'<text x="{x + dx}" y="{y + dy}" fill="{OCHRE}" font-style="italic">{lab}</text>')
# the three vectors: v solid, v1 dashed, v2 dotted (colour is not the only cue)
for vv, color, dash, lab, dx in [(v, BLUE, "", "v (70°)", 4), (v1, GREEN, "8 4", "v1 (110°)", 8),
                                 (v2, RED, "2 3", "v2 (130°)", -80)]:
    out.append(arrow(vv, color, dash))
    x, y = px(vv[0] * 1.07, vv[1] * 1.07)
    out.append(f'<text x="{x + dx}" y="{y}" fill="{color}">{lab}</text>')
# arc showing the net rotation of 60 degrees from v to v2, radius 70 px
r = 70
p0, p1 = px(cos(radians(ang[0])), sin(radians(ang[0])), r), px(cos(radians(ang[2])), sin(radians(ang[2])), r)
out.append(f'<path d="M{p0[0]} {p0[1]}A{r} {r} 0 0 0 {p1[0]} {p1[1]}" stroke="{RED}" '
           f'stroke-width="2" fill="none"/>')
mid = px(cos(radians(100)), sin(radians(100)), r + 16)
out.append(f'<text x="{mid[0] - 14}" y="{mid[1]}" fill="{RED}">{ang[2] - ang[0]:.0f}°</text>')
# angle between normals, 30 degrees, radius 120 px
r2 = 120
q0, q1 = px(1, 0, r2), px(cos(radians(N_DEG)), sin(radians(N_DEG)), r2)
out.append(f'<path d="M{q0[0]} {q0[1]}A{r2} {r2} 0 0 0 {q1[0]} {q1[1]}" stroke="{OCHRE}" '
           f'stroke-width="1.5" fill="none"/>')
out.append(f'<text x="{q0[0] + 6}" y="{q0[1] - 12}" fill="{OCHRE}">{N_DEG - M_DEG}°</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("angles of v, v1, v2:", [round(a, 6) for a in ang])
