"""Closure decides whether a set of vectors is a vector space, shown in the plane R^2.

Left: a line through the origin is a subspace; the sum of two of its vectors stays on it.
Middle: the same kind of line shifted off the origin is not; the sum of two of its vectors
falls off the line, and the origin is not on it. Right: the unit vectors are not a vector
space either; v + v has length 2 and leaves the unit circle.
Used by content/algebra/linear-algebra/vector-spaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/subspace-closure.py
"""
from math import atan2, cos, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 270
SCALE = [32, 32, 52]        # pixels per unit in each panel
ORIGINS = [(115, 150), (345, 185), (540, 160)]  # pixel position of the origin in each panel
SLOPE, SHIFT = 0.5, 1.5     # left line y = SLOPE x; middle line y = SLOPE x + SHIFT


def P(panel, x, y):
    """Point (x, y) of a panel -> integer pixel coordinates."""
    ox, oy = ORIGINS[panel]
    return round(ox + SCALE[panel] * x), round(oy - SCALE[panel] * y)


def arrow(p, q, color, width=2, dash=""):
    """Arrow from pixel p to pixel q, with a filled head at q."""
    ang = atan2(q[1] - p[1], q[0] - p[0])
    L, hw = 10, 4.5
    bx, by = q[0] - L * cos(ang), q[1] - L * sin(ang)
    h1 = (round(bx + hw * sin(ang)), round(by - hw * cos(ang)))
    h2 = (round(bx - hw * sin(ang)), round(by + hw * cos(ang)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{p[0]} {p[1]}L{round(bx)} {round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]},{q[1]} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}" '
            f'stroke="none"/>')


def text(x, y, s, color=INK, anchor="start", size=12, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}"{st}>{s}</text>')


def axes(panel, xr, yr):
    a, b = P(panel, xr[0], 0), P(panel, xr[1], 0)
    c, d = P(panel, 0, yr[0]), P(panel, 0, yr[1])
    return (f'<path d="M{a[0]} {a[1]}H{b[0]}M{c[0]} {c[1]}V{d[1]}" stroke="#9a948e" '
            f'stroke-width="1"/>')


def on_line(v, shift):
    return abs(v[1] - (SLOPE * v[0] + shift)) < 1e-12


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']

# --- Left: subspace, the line y = x/2 through the origin ---
u, v = (2.0, 1.0), (1.0, 0.5)
s = add(u, v)
assert on_line(u, 0) and on_line(v, 0) and on_line(s, 0)
out.append(axes(0, (-3.2, 3.2), (-2.6, 2.6)))
a, b = P(0, -3.2, -1.6), P(0, 3.2, 1.6)
out.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{GREEN}" stroke-width="5" '
           f'stroke-opacity="0.35"/>')
o = P(0, 0, 0)
# u + v is drawn 12 px below the line (same length and direction) so it does not hide u and v
nx, ny = SLOPE / hypot(1, SLOPE) * 12, 1 / hypot(1, SLOPE) * 12
sh = lambda q: (round(q[0] + nx), round(q[1] + ny))
out.append(arrow(sh(o), sh(P(0, *s)), INK, 1.5, "5 3"))
out.append(arrow(o, P(0, *u), BLUE, 2.5))
out.append(arrow(P(0, *u), P(0, *s), RED, 2.5))
out.append(f'<circle cx="{o[0]}" cy="{o[1]}" r="3.5" fill="{INK}"/>')
out.append(text(o[0] - 6, o[1] + 16, "0", anchor="end", italic=True))
q = P(0, *u)
out.append(text(q[0] - 2, q[1] - 10, "u", BLUE, "middle", italic=True))
q = P(0, 2.5, 1.25)
out.append(text(q[0] - 2, q[1] - 10, "v", RED, "middle", italic=True))
q = sh(P(0, *s))
out.append(text(q[0] + 2, q[1] + 18, "u + v", INK, "middle", italic=True))
a = P(0, -3.0, -1.5)
out.append(text(a[0] + 4, a[1] + 20, "W", GREEN, italic=True))

# --- Middle: the shifted line y = x/2 + 3/2 ---
u, v = (-2.0, 0.5), (1.0, 2.0)
s = add(u, v)
assert on_line(u, SHIFT) and on_line(v, SHIFT) and not on_line(s, SHIFT)
out.append(axes(1, (-3.2, 3.2), (-1.2, 3.0)))
a, b = P(1, -3.2, SLOPE * -3.2 + SHIFT), P(1, 2.4, SLOPE * 2.4 + SHIFT)
out.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{OCHRE}" stroke-width="5" '
           f'stroke-opacity="0.4"/>')
o = P(1, 0, 0)
out.append(f'<path d="M{P(1, *u)[0]} {P(1, *u)[1]}L{P(1, *s)[0]} {P(1, *s)[1]}'
           f'L{P(1, *v)[0]} {P(1, *v)[1]}" fill="none" stroke="#9a948e" stroke-dasharray="3 3"/>')
out.append(arrow(o, P(1, *u), BLUE, 2.5))
out.append(arrow(o, P(1, *v), RED, 2.5))
out.append(arrow(o, P(1, *s), INK, 1.5, "5 3"))
for w in (u, v):
    q = P(1, *w)
    out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="3.5" fill="{OCHRE}"/>')
q = P(1, *s)
out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
out.append(text(o[0] + 6, o[1] + 16, "0", italic=True))
q = P(1, *u)
out.append(text(q[0] - 6, q[1] + 18, "u", BLUE, "middle", italic=True))
q = P(1, *v)
out.append(text(q[0] + 10, q[1] + 4, "v", RED, italic=True))
q = P(1, *s)
out.append(text(q[0] - 10, q[1] - 4, "u + v", INK, "end", italic=True))
out.append(text(q[0] - 10, q[1] + 10, "off the line", INK, "end", size=10))

# --- Right: unit vectors ---
th = radians(35)
v = (cos(th), sin(th))
vv = add(v, v)
assert abs(hypot(*v) - 1) < 1e-12 and abs(hypot(*vv) - 2) < 1e-12
out.append(axes(2, (-1.6, 2.1), (-1.5, 1.7)))
o = P(2, 0, 0)
out.append(f'<circle cx="{o[0]}" cy="{o[1]}" r="{SCALE[2]}" fill="none" stroke="{OCHRE}" '
           f'stroke-width="5" stroke-opacity="0.4"/>')
out.append(arrow(o, P(2, *v), BLUE, 2.5))
out.append(arrow(P(2, *v), P(2, *vv), BLUE, 2.5, "6 3"))
q = P(2, *v)
out.append(text(q[0] - 2, q[1] - 10, "v", BLUE, "end", italic=True))
q = P(2, *vv)
out.append(text(q[0] + 10, q[1] - 2, "v + v", INK, italic=True))
out.append(text(q[0] + 10, q[1] + 12, f"length {hypot(*vv):.0f}", INK, size=10))
out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
q = P(2, -0.72, -0.72)
out.append(text(q[0] - 6, q[1] + 10, "|v| = 1", OCHRE, "end", italic=True))

# --- Panel titles ---
for x, t1, t2 in [(115, "line through 0", "a subspace: closed"),
                  (345, "line shifted off 0", "not a subspace"),
                  (565, "unit vectors", "not a vector space")]:
    out.append(text(x, 20, t1, anchor="middle", size=13))
    out.append(text(x, 36, t2, anchor="middle", size=11))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
