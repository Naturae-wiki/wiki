"""The worked example of the page: a = (1,1,0), b = (0,1,1), c = (1,0,1) form a basis of R^3,
and the vector (2,3,1) has components 2, 1, 0 in it.

Left: the three basis vectors from the origin, in an oblique 3D view. Right: (2,3,1) reached
tip to tail as a + a + b (c is not needed, its component is 0), with dotted guides down to
the xy-plane for depth. The components are found by solving the 3x3 linear system.
Used by content/algebra/linear-algebra/bases-and-dimension.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/basis-coordinates.py
"""
from fractions import Fraction
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#9a948e"
W, H = 640, 300
S = 58                                    # pixels per unit along y and z
KX, KY = 0.6, 0.32                       # the x axis comes towards the viewer, down-left
ORIGINS = [(140, 190), (385, 200)]        # pixel position of the origin in each panel

A, B, C = (1, 1, 0), (0, 1, 1), (1, 0, 1)
V = (2, 3, 1)


def solve3(cols, rhs):
    """Solve c1 cols[0] + c2 cols[1] + c3 cols[2] = rhs exactly (Cramer's rule)."""
    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    M = [[cols[j][i] for j in range(3)] for i in range(3)]
    d = det(M)
    out = []
    for k in range(3):
        Mk = [[rhs[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]
        out.append(Fraction(det(Mk), d))
    return d, out


DET, COEF = solve3((A, B, C), V)
assert DET != 0 and COEF == [2, 1, 0]


def P(panel, p):
    """3D point -> integer pixel coordinates (oblique projection)."""
    x, y, z = p
    ox, oy = ORIGINS[panel]
    return round(ox + S * (y - KX * x)), round(oy - S * (z - KY * x))


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def scale(k, v):
    return tuple(k * c for c in v)


def arrow(p, q, color, width=2.5, dash=""):
    ang = atan2(q[1] - p[1], q[0] - p[0])
    L, hw = 11, 4.5
    bx, by = q[0] - L * cos(ang), q[1] - L * sin(ang)
    h1 = (round(bx + hw * sin(ang)), round(by - hw * cos(ang)))
    h2 = (round(bx - hw * sin(ang)), round(by + hw * cos(ang)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{p[0]} {p[1]}L{round(bx)} {round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]},{q[1]} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>')


def line(p, q, color=GREY, dash="2 3", width=1):
    return (f'<path d="M{p[0]} {p[1]}L{q[0]} {q[1]}" stroke="{color}" stroke-width="{width}" '
            f'stroke-dasharray="{dash}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, italic=False, bold=False):
    st = (' font-style="italic"' if italic else "") + (' font-weight="bold"' if bold else "")
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}"{st}>{s}</text>')


def floor(panel, nx, ny):
    """Unit grid on the xy-plane, a depth cue for the oblique view."""
    d = "".join(f"M{P(panel, (i, 0, 0))[0]} {P(panel, (i, 0, 0))[1]}"
                f"L{P(panel, (i, ny, 0))[0]} {P(panel, (i, ny, 0))[1]}" for i in range(1, nx + 1))
    d += "".join(f"M{P(panel, (0, j, 0))[0]} {P(panel, (0, j, 0))[1]}"
                 f"L{P(panel, (nx, j, 0))[0]} {P(panel, (nx, j, 0))[1]}" for j in range(1, ny + 1))
    return [f'<path d="{d}" stroke="#d8d3cc" stroke-width="1"/>']


def axes(panel, xmax, ymax, zmax):
    o = P(panel, (0, 0, 0))
    res = []
    for end, name in (((xmax, 0, 0), "x"), ((0, ymax, 0), "y"), ((0, 0, zmax), "z")):
        q = P(panel, end)
        res.append(f'<path d="M{o[0]} {o[1]}L{q[0]} {q[1]}" stroke="{GREY}" stroke-width="1"/>')
        dx = {"x": -10, "y": 8, "z": 0}[name]
        dy = {"x": 10, "y": 4, "z": -6}[name]
        res.append(text(q[0] + dx, q[1] + dy, name, GREY, "middle", italic=True))
    return res


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']

# --- Left: the basis ---
out += floor(0, 1, 1)
out += axes(0, 1.9, 2.0, 1.8)
o = P(0, (0, 0, 0))
for vec, color, dash, name, (dx, dy) in ((A, RED, "", "a = (1, 1, 0)", (6, 14)),
                                         (B, BLUE, "", "b = (0, 1, 1)", (6, -4)),
                                         (C, GREEN, "6 3", "c = (1, 0, 1)", (-8, -6))):
    q = P(0, vec)
    out.append(line(q, P(0, (vec[0], vec[1], 0))))
    out.append(arrow(o, q, color, dash=dash))
    out.append(text(q[0] + dx, q[1] + dy, name, color, "end" if dx < 0 else "start"))
out.append(text(130, 24, "a basis of R³", anchor="middle", size=13))
out.append(text(130, 40, f"independent: det = {DET}", anchor="middle", size=11))

# --- Right: v = 2a + 1b + 0c ---
out += floor(1, 2, 3)
out += axes(1, 3.0, 3.8, 1.8)
o = P(1, (0, 0, 0))
p1, p2, p3 = P(1, A), P(1, scale(2, A)), P(1, V)
out.append(line(p3, P(1, (V[0], V[1], 0))))
out.append(arrow(o, p3, INK, 2.5))
out.append(arrow(o, p1, RED))
out.append(arrow(p1, p2, RED, dash="6 3"))
out.append(arrow(p2, p3, BLUE))
out.append(text(p1[0] - 4, p1[1] + 16, "a", RED, "end", italic=True))
out.append(text(p2[0] - 4, p2[1] + 16, "a", RED, "end", italic=True))
out.append(text(p2[0] + 12, p2[1] - 2, "b", BLUE, italic=True))
out.append(text(p3[0] + 8, p3[1] - 6, f"v = {V}", INK))
q = P(1, (1, 1.5, 0.5))
out.append(text(q[0] - 4, q[1] - 10, "v", INK, "end", italic=True))
lab = " + ".join(f"{c}{n}" for c, n in zip(COEF, "abc"))
out.append(text(400, 24, f"v = {lab}", anchor="middle", size=13))
out.append(text(400, 40, f"components ({', '.join(str(c) for c in COEF)}) in the basis a, b, c",
                anchor="middle", size=11))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
