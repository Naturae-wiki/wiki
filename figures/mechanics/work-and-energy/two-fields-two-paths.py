"""The same two paths in a conservative and a non-conservative force field.

Left: F = k(y, x), with zero curl. Right: F = k(-y, x), with curl 2k. k = 1 N/m. Both fields
are integrated numerically along two routes from A = (0, 0) to B = (2, 3) (metres).
Used by content/mechanics/work-and-energy/conservative-forces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/two-fields-two-paths.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2.0, extra="", size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by = x1 - size * ux, y1 - size * uy
    half = 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
A, B, UNIT, Y0 = (0.0, 0.0), (2.0, 3.0), 76, 290
FIELDS = [(50, lambda x, y: (y, x), "conservative", f"({it('y')}, {it('x')})"),
          (385, lambda x, y: (-y, x), "not conservative", f"(−{it('y')}, {it('x')})")]
ROUTES = [(BLUE, "", (2.0, 0.0)), (RED, "7 4", (0.0, 3.0))]


def work(field, corner, n=200):
    """Midpoint-rule work (J) along A -> corner -> B."""
    total = 0.0
    for (xa, ya), (xb, yb) in ((A, corner), (corner, B)):
        dx, dy = (xb - xa) / n, (yb - ya) / n
        for i in range(n):
            fx, fy = field(xa + (i + 0.5) * dx, ya + (i + 0.5) * dy)
            total += fx * dx + fy * dy
    return total


for ox, field, title, formula in FIELDS:
    def px(x):
        return ox + 38 + UNIT * x

    def py(y):
        return Y0 - UNIT * y

    out.append(text(px(1), 16, title))
    out.append(text(px(1), 34, f"{it('F')} = {it('k')} {formula}"))
    for i in range(5):
        for j in range(6):
            x, y = 0.5 * i, 0.25 + 0.5 * j
            fx, fy = field(x, y)
            s = 5.2                          # pixels per newton, half length
            if i in (0, 4):
                continue
            out.append(arrow(px(x) - s * fx, py(y) + s * fy, px(x) + s * fx, py(y) - s * fy, OCHRE, 1.3, size=5))
    for (color, dash, corner), (tx, ty, anchor) in zip(ROUTES, [(2, 1.3, "start"), (0, 1.6, "end")]):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(line(f"M{px(A[0]):.0f} {py(A[1]):.0f}L{px(corner[0]):.0f} {py(corner[1]):.0f}"
                        f"L{px(B[0]):.0f} {py(B[1]):.0f}", color, 2.5, extra))
        w = f"{work(field, corner):+.0f} J".replace("-", "−")
        out.append(text(px(tx) + (10 if tx else -10), py(ty), w, color, anchor, ' font-size="15"'))
        # direction of travel on the vertical leg
        cx, cy = px(corner[0]), py(1.8 if tx else 1.2)
        out.append(f'<polygon points="{cx:.0f},{cy - 9:.0f} {cx - 6:.0f},{cy + 3:.0f} {cx + 6:.0f},{cy + 3:.0f}" '
                   f'fill="{color}"/>')
    for (x, y), name, dx, dy in [(A, "A", -12, 14), (B, "B", 13, -4)]:
        out.append(f'<circle cx="{px(x):.0f}" cy="{py(y):.0f}" r="4.5"/>')
        out.append(text(px(x) + dx, py(y) + dy, it(name)))
    out.append(text(px(1), Y0 + 20, "2 m"))
    out.append(text(px(2) + 10, py(0.6), "3 m", INK, "start"))
out.append(line("M150 334h30", BLUE, 2.5))
out.append(text(188, 338, "route 1: along, then up", BLUE, "start"))
out.append(line("M370 334h30", RED, 2.5, ' stroke-dasharray="7 4"'))
out.append(text(408, 338, "route 2: up, then along", RED, "start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
