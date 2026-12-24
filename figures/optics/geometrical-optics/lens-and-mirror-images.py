"""Image formation by a thin converging lens and by a concave mirror, with the principal rays.

Both have f = 100 (drawing units) and an object at s = 170; the image distance and height come
from 1/s + 1/s' = 1/f and m = -s'/s, and every ray is drawn from the object tip to the image tip.
In the paraxial approximation all the bending is drawn on the plane of the lens or of the vertex,
and the mirror is drawn flatter than its true curvature.
Used by content/optics/geometrical-optics/mirrors-and-lenses.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/geometrical-optics/lens-and-mirror-images.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 470
F, S, Y = 100.0, 170.0, 48.0                   # focal length, object distance, object height
SI = 1 / (1 / F - 1 / S)                       # image distance
YI = -SI / S * Y                               # image height
STYLE = [(RED, ""), (BLUE, "7 4"), (GREEN, "2 4")]


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def ray(points, style, heads=(0.5,)):
    """Polyline with an arrowhead at the given fraction of each segment."""
    color, dash = style
    d = f' stroke-dasharray="{dash}"' if dash else ""
    path = "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    s = f'<path d="M{path}" stroke="{color}" stroke-width="1.8" fill="none"{d}/>'
    for (x1, y1), (x2, y2), at in zip(points, points[1:], heads):
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy, tx, ty = dx / n, dy / n, x1 + at * dx, y1 + at * dy
        s += (f'<polygon fill="{color}" points="{tx:.1f},{ty:.1f} '
              f'{tx - 9 * ux + 4 * uy:.1f},{ty - 9 * uy - 4 * ux:.1f} '
              f'{tx - 9 * ux - 4 * uy:.1f},{ty - 9 * uy + 4 * ux:.1f}"/>')
    return s


def arrow(x, axis, h):
    """Object or image: thick vertical arrow of height h (positive upwards) on the axis."""
    k = 1 if h > 0 else -1
    return (f'<path d="M{x:.1f} {axis}V{axis - h + 6 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
            f'<polygon fill="{INK}" points="{x:.1f},{axis - h:.1f} {x - 6:.1f},{axis - h + 11 * k:.1f}'
            f' {x + 6:.1f},{axis - h + 11 * k:.1f}"/>')


def span(x1, x2, y, label):
    """Dimension line between two columns."""
    m = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f} {y}H{x2:.1f}M{x1 + 7:.1f} {y - 4}l-7 4l7 4M{x2 - 7:.1f} {y - 4}'
            f'l7 4l-7 4" stroke="{INK}" fill="none"/>' + text(m - 5, y + 16, label))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Lens: light travels to the right ---
X, A = 260, 82                                # plane of the lens, optical axis
tip, img = (X - S, A - Y), (X + SI, A - YI)
out.append(f'<path d="M20 {A}H640" stroke="{INK}"/>')
out.append(f'<path d="M{X} 8Q{X + 16} {A} {X} 166Q{X - 16} {A} {X} 8z" fill="{BLUE}" '
           f'fill-opacity="0.15" stroke="{INK}"/>')
out.append(ray([tip, (X, A - Y), img], STYLE[0]))
out.append(ray([tip, (X, A), img], STYLE[1]))
out.append(ray([tip, (X, A - YI), img], STYLE[2], (0.36, 0.4)))
out.append(arrow(X - S, A, Y))
out.append(arrow(X + SI, A, YI))
for x, s, dy in [(X - F, "F", -8), (X + F, "F′", -8)]:
    out.append(f'<circle cx="{x}" cy="{A}" r="3.5" fill="{INK}"/>')
    out.append(text(x - 4, A + dy, s))
out.append(text(X - S - 10, A - 20, "object", "end"))
out.append(text(X + SI + 12, A - 8, "real image"))
out.append(span(X - S, X, 180, it("s")))
out.append(span(X, X + SI, 180, it("s′")))

# --- Mirror: light travels to the right, then back to the left ---
X, A = 560, 318                               # vertex of the mirror, optical axis
tip, img = (X - S, A - Y), (X - SI, A - YI)
out.append(f'<path d="M20 {A}H640" stroke="{INK}"/>')
R = 2 * F
sag = 7                                       # schematic: the true depth would be 19
out.append(f'<path d="M{X + 2 - sag} {A - 88}Q{X + 2 + sag} {A} {X + 2 - sag} {A + 88}" '
           f'stroke="{INK}" stroke-width="5" fill="none"/>')
out.append(ray([tip, (X, A - Y), img], STYLE[0], (0.5, 0.75)))
out.append(ray([tip, (X, A), img], STYLE[1], (0.6, 0.6)))
out.append(ray([tip, (X, A - YI), img], STYLE[2], (0.36, 0.4)))
out.append(arrow(X - S, A, Y))
out.append(arrow(X - SI, A, YI))
for x, s in [(X - F, "F"), (X - R, "C")]:
    out.append(f'<circle cx="{x}" cy="{A}" r="3.5" fill="{INK}"/>')
    out.append(text(x - 4, A - 8, s))
out.append(text(X - S + 2, A - Y - 9, "object", "middle"))
out.append(text(X - SI - 10, A + 24, "real image", "end"))
out.append(span(X - S, X, 416, it("s")))
out.append(span(X - SI, X, 440, it("s′")))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
