"""The Laplacian compares a value with the average of its neighbours, on a line and on a circle.

Used by content/geometry/vector-and-tensor-calculus/laplacian.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/laplacian-neighbour-average.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py


def arrow(x0, y0, x1, y1, color=INK, width=1.5, head=6):
    """Straight arrow between two pixel points."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * cos(a), y1 - head * sin(a)
    sx, sy = 0.45 * head * sin(a), 0.45 * head * cos(a)
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{bx + sx:.1f} {by - sy:.1f}L{bx - sx:.1f} {by + sy:.1f}z" '
            f'fill="{color}"/>')


def text(x, y, s, color=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>'


def poly(points, extra):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}" {extra}/>'


def write(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


out = []
# --- Left: a curve f(x) and the averages of two neighbours a distance h away ---


def f(x):
    return 1.5 + sin(x)


X = lambda x: 40 + x / (2 * pi) * 260             # noqa: E731
Y = lambda y: 240 - y / 3 * 200                   # noqa: E731
H = 0.85
out.append(f'<path d="M40 34V240H304" stroke="{INK}"/>')
out.append(poly([(X(i * pi / 24), Y(f(i * pi / 24))) for i in range(49)], f'stroke="{INK}" stroke-width="2"'))
for x0, color, dash in ((pi / 2, BLUE, "6 3"), (3 * pi / 2, RED, "2 3")):
    a, b = f(x0 - H), f(x0 + H)
    mean = (a + b) / 2
    out.append(f'<path d="M{X(x0 - H):.1f} {Y(a):.1f}L{X(x0 + H):.1f} {Y(b):.1f}" stroke="{color}" '
               f'stroke-width="1.8" stroke-dasharray="{dash}"/>')
    for x, y in ((x0 - H, a), (x0 + H, b)):
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.5" fill="{INK}"/>')
    out.append(arrow(X(x0), Y(f(x0)), X(x0), Y(mean), color, 2))
    out.append(f'<circle cx="{X(x0):.1f}" cy="{Y(f(x0)):.1f}" r="4.5" fill="{color}"/>')
    out.append(f'<path d="M{X(x0):.1f} 240v-5M{X(x0 - H):.1f} 240v-5M{X(x0 + H):.1f} 240v-5" stroke="{INK}"/>')
    out.append(text(X(x0 - H) - 4, 255, f'x−h', size=11))
    out.append(text(X(x0), 255, "x", size=11))
    out.append(text(X(x0 + H) + 4, 255, f'x+h', size=11))
out.append(text(X(pi / 2) + 14, Y(f(pi / 2)) - 12, f'above average: f″ &lt; 0', BLUE))
out.append(text(X(3 * pi / 2), Y(f(3 * pi / 2)) + 22, f'below average: f″ &gt; 0', RED))
out.append(text(28, 38, "f", size=13))
out.append(text(170, 18, "(a) along a line", size=13))

# --- Right: values on a circle of radius R minus the value at its centre, in units of R² ---
PX = lambda a: 382 + a / 360 * 260                # noqa: E731
PY = lambda v: 137 - v * 75                       # noqa: E731
out.append(f'<path d="M382 34V240M382 {PY(0):.1f}H642" stroke="{INK}"/>')
for v in (-1, 0, 1):
    out.append(f'<path d="M382 {PY(v):.1f}h-4" stroke="{INK}"/>')
    out.append(text(374, PY(v) + 4, f"{v}".replace("-", "−"), anchor="end", size=11))
for a in (90, 180, 270, 360):
    out.append(f'<path d="M{PX(a):.1f} {PY(0) - 3:.1f}v6" stroke="{INK}"/>')
    out.append(text(PX(a), 255, f"{a}°", size=11))
out.append(text(382, 255, "0°", size=11))
out.append(f'<path d="M382 {PY(1):.1f}H642" stroke="{RED}" stroke-width="2.2" stroke-dasharray="2 3"/>')
wave = [(PX(a), PY(cos(2 * a * pi / 180))) for a in range(0, 361, 6)]
out.append(poly(wave, f'stroke="{GREEN}" stroke-width="2"'))
out.append(text(512, PY(1) - 9, f'x² + y²: average R², Laplacian 4', RED))
out.append(text(512, PY(-1) + 18, f'x² − y²: average 0, Laplacian 0', GREEN))
out.append(f'<text transform="translate(346 137) rotate(-90)" text-anchor="middle" font-size="12" fill="{INK}">'
           f'value − centre, units of R²</text>')
out.append(text(512, 18, "(b) around a circle, against the angle", size=13))
write(out, 660, 266)
