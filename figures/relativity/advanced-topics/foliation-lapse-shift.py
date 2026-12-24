"""Slicing spacetime into spaces of constant time (ADM formalism). Time runs upwards.

Left: two neighbouring slices t and t + dt. The unit normal at P, followed for the proper time N dt,
reaches the point A of the next slice; the event with the same space coordinates as P is B, displaced
by the shift N^i c dt along the slice.
Right: extrinsic curvature in flat spacetime. The slice (c tau)^2 = (ct)^2 - x^2, with c tau = 1, and
its mirror image; the unit normals are proportional to (ct, x) and are computed at several points.
Upper slice: normals spread, K = 3/(c tau) > 0. Lower slice: normals converge, K < 0.
Used by content/relativity/advanced-topics/adm-formalism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/advanced-topics/foliation-lapse-shift.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def poly(pts, color, extra=""):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"{extra}/>')


def arrow(a, b, color, extra=""):
    """Straight arrow from a to b, in pixels."""
    n = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    p, q = b[0] - 9 * u, b[1] - 9 * v
    return (f'<path d="M{a[0]:.1f} {a[1]:.1f}L{p:.1f} {q:.1f}" stroke="{color}" stroke-width="2.2"{extra}/>'
            f'<path d="M{b[0]:.1f} {b[1]:.1f}L{p - 4 * v:.1f} {q + 4 * u:.1f}L{p + 4 * v:.1f} {q - 4 * u:.1f}z" '
            f'fill="{color}"/>')


def low(x):
    """Lower slice, left panel: pixel row at pixel column x."""
    return 252 - 26 * (1 - ((x - 165) / 150) ** 2)


def up(x):
    return 118 - 34 * (1 - ((x - 165) / 150) ** 2)


MID = ' text-anchor="middle"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: lapse and shift ---
xs = range(20, 311, 10)
out.append(poly([(x, low(x)) for x in xs], INK) + poly([(x, up(x)) for x in xs], INK))
P = (120, low(120))
slope = -(low(121) - low(119)) / 2            # rise of the slice at P, upwards positive
# With light at 45 degrees the normal is the mirror image of the tangent: tangent (1, s), normal (s, 1)
xa = P[0]
for _ in range(50):                           # intersection of the normal with the upper slice
    xa = P[0] + slope * (P[1] - up(xa))
A, xb = (xa, up(xa)), 218
B = (xb, up(xb))
out.append(arrow(P, A, RED))
out.append(arrow(P, B, BLUE, ' stroke-dasharray="7 4"'))
arc = [(A[0] + (xb - A[0]) * k / 12, up(A[0] + (xb - A[0]) * k / 12) - 9) for k in range(12)]
out.append(poly(arc, GREEN) + arrow(arc[-1], (xb, up(xb) - 9), GREEN))
for p in (P, A, B):
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="{INK}"/>')
out.append(text(P[0], P[1] + 21, "P", MID) + text(A[0] - 14, A[1] - 5, "A", MID) + text(B[0] + 14, B[1] - 6, "B", MID))
out.append(text(112, 170, "time", f' text-anchor="end" fill="{RED}"') + text(112, 187, "N c dt", f' text-anchor="end" fill="{RED}"'))
out.append(text(138, 62, 'shift N<tspan font-size="10" dy="-5">i</tspan><tspan dy="5"> c dt</tspan>', f' fill="{GREEN}"'))
out.append(text(188, 178, "same", f' fill="{BLUE}"') + text(188, 195, "coordinates", f' fill="{BLUE}"'))
out.append(text(310, 278, "slice t", ' text-anchor="end"'))
out.append(text(316, 140, "slice t + dt", ' text-anchor="end"'))
out.append(text(165, 22, "Lapse and shift", MID + ' font-weight="bold"'))
# --- right: extrinsic curvature ---
S, X0 = 105, 510
out.append(text(X0, 22, "Extrinsic curvature", MID + ' font-weight="bold"'))
for sign, base, color in ((1, 150, RED), (-1, 242, BLUE)):
    def px(x):
        return X0 + S * x

    def py(x):
        return base - sign * S * (sqrt(1 + x * x) - 1)
    out.append(poly([(px(k / 10), py(k / 10)) for k in range(-12, 13)], INK))
    for x in (-0.95, -0.5, 0, 0.5, 0.95):
        t = sqrt(1 + x * x)
        L = 40
        out.append(arrow((px(x), py(x)), (px(x) + sign * L * x, py(x) - L * t), color))
out.append(text(X0, 172, "normals spread: K &gt; 0", MID + f' fill="{RED}"'))
out.append(text(X0, 306, "normals converge: K &lt; 0", MID + f' fill="{BLUE}"'))
out.append(text(165, 306, "time upwards, light at 45°", MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
