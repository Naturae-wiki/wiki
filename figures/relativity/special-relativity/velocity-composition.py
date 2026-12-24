"""Relativistic composition of velocities.

Left: speed u in S of a body with velocity u' in S', when S' moves at v along the same line, for
three values of v; thin slanted lines are the Galilean sum. Right: composition of two perpendicular
velocities, 0.6 c along x and 0.8 c along y, in the two possible orders. The results have the same
length but different directions, and stay inside the circle of radius c; the Galilean sum has
length c.
Used by content/relativity/special-relativity/relativistic-velocity-addition.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/velocity-composition.py
"""
from math import hypot, sqrt
from pathlib import Path

W, H = 660, 370

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")




def add(v, ux, uy=0.0):
    """Velocity in S (over c) of a body with velocity (ux, uy) in S', which moves at v along x."""
    d = 1 + v * ux
    return (ux + v) / d, uy * sqrt(1 - v * v) / d


# --- Left panel: collinear composition ---
def p(a, b):
    return 180 + 125 * a, 170 - 125 * b


out = [text(180, 22, "Along one line")]
out.append(line([p(-1, 1), p(-1, -1), p(1, -1)], INK, 1.2) + line([p(-1, 1), p(1, 1), p(1, -1)], INK, 1, "2 3"))
for t in (-1, 0, 1):
    out.append(text(p(t, 0)[0], 314, str(t).replace("-", "−")))
    out.append(text(48, p(0, t)[1] + 5, str(t).replace("-", "−"), anchor="end"))
out.append(text(180, 334, "velocity in S′, u′/c"))
out.append('<text transform="translate(24 170) rotate(-90)" text-anchor="middle" font-size="13">velocity in S, u/c</text>')
for v, color, dash, (tx, ty) in ((0.0, INK, "", (0.62, 0.36)), (0.5, BLUE, "9 4", (-0.30, -0.10)),
                                 (0.9, RED, "", (-0.78, 0.86))):
    pts = [p(k / 40 - 1, add(v, k / 40 - 1)[0]) for k in range(81)]
    out.append(line(pts, color, 2.4, dash))
    if v:
        out.append(line([p(-1, v - 1), p(1 - v, 1)], color, 1, "2 3"))
    out.append(text(*p(tx, ty), f"{v:g} c" if v else "v = 0", color, "start" if v == 0 else "middle"))


# --- Right panel: perpendicular composition ---
def q(a, b):
    return 385 + 240 * a, 300 - 240 * b


out.append(text(505, 22, "At right angles: 0.6 c and 0.8 c"))
out.append(arrow(*q(0, 0), *q(1.1, 0), w=1.2) + arrow(*q(0, 0), *q(0, 1.1), w=1.2))
out.append(f'<path d="M{q(1, 0)[0]} {q(1, 0)[1]}A240 240 0 0 0 {q(0, 1)[0]} {q(0, 1)[1]}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(text(q(1, 0)[0], 318, "c") + text(q(0, 1)[0] - 8, q(0, 1)[1] + 5, "c", anchor="end"))
a = add(0.6, 0.0, 0.8)
b = add(0.8, 0.0, 0.6)[::-1]
out.append(arrow(*q(0, 0), *q(0.6, 0.8), INK, 1.5, "3 3"))
out.append(arrow(*q(0, 0), *q(*a), BLUE, 2.6))
out.append(arrow(*q(0, 0), *q(*b), RED, 2.6, "9 4"))
out.append(text(q(0.6, 0.8)[0] + 6, q(0.6, 0.8)[1] - 4, "Galilean sum", INK, "start"))
out.append(text(q(*a)[0] - 38, q(*a)[1] + 66, f"A: ({a[0]:.2f}, {a[1]:.2f})", BLUE, "start"))
out.append(text(*q(0.03, 0.85), f"B: ({b[0]:.2f}, {b[1]:.2f})", RED, "start"))
out.append(text(505, 334, "velocity in S, components over c"))
out.append(text(330, 360, "Thin slanted lines on the left: Galilean sum u′ + v. Dotted border and arc: the limit c."))
write(out)
