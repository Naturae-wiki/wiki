"""A string of length 1.2 m under tension 80 N, with a point load of 6 N.

Left: the shape is glued from the two straight lines that fit one end each. Right: reciprocity,
the deflection at 0.6 m for a load at 0.3 m equals the one at 0.3 m for a load at 0.6 m.
Used by content/differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/greens-functions/loaded-string-greens-function.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270


def text(x, y, s, color=INK, anchor="start", size=12):
    """A label; *x* in the string is set in italics."""
    parts = s.replace("-", "−").split("*")
    s = "".join(f'<tspan font-style="italic">{p}</tspan>' if i % 2 else p
                for i, p in enumerate(parts))
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.0, dash=""):
    """A polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def dot(x, y, color=INK, hollow=False):
    fill = "white" if hollow else color
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """A straight arrow from (x0, y0) to (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    tip = f"{x1:.1f},{y1:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}"
    return line([(x0, y0), (bx, by)], color, width) + f'<polygon points="{tip}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

L, TENSION, F = 1.2, 80.0, 6.0             # m, N, N
Y0, U_MAX, HEIGHT = 74, 25.0, 145          # rest line (pixel row), depth scale in mm, pixels


def u(x, xs):
    """Deflection in mm at x for the load at xs."""
    return 1000 * F / TENSION * min(x, xs) * (L - max(x, xs)) / L


def py(mm):
    return Y0 + mm / U_MAX * HEIGHT


for left, title in ((52, "Two solutions joined at *x*′"), (386, "Reciprocity")):
    px = lambda x, left=left: left + x / L * 256
    out.append(text(left + 128, 16, title, anchor="middle", size=13))
    out.append(line([(left, Y0), (left + 256, Y0)], INK, 1, "2 4"))
    out.append(line([(left, Y0), (left, Y0 + HEIGHT), (left + 256, Y0 + HEIGHT)]))
    for x in (0, 0.3, 0.6, 0.9, 1.2):
        out.append(line([(px(x), Y0 + HEIGHT), (px(x), Y0 + HEIGHT + 4)]))
        out.append(text(px(x), Y0 + HEIGHT + 17, f"{x:g}", anchor="middle"))
    for mm in (0, 5, 10, 15, 20, 25):
        out.append(line([(left - 4, py(mm)), (left, py(mm))]))
        out.append(text(left - 7, py(mm) + 4, f"{mm}", anchor="end"))
    out.append(text(left + 128, Y0 + HEIGHT + 38, "position *x* (m)", anchor="middle"))
out.append('<text transform="translate(14 146) rotate(-90)" text-anchor="middle">deflection, downwards (mm)</text>')

# Left panel: slopes in mm per m on the two sides of the load.
px = lambda x: 52 + x / L * 256
top, s1, s2 = u(0.3, 0.3), u(0.3, 0.3) / 0.3, u(0.3, 0.3) / 0.9
out.append(line([(px(0.3), py(top)), (px(24 / s1), py(24))], RED, 1.5, "6 4"))
out.append(line([(px(0.3), py(top)), (px(0), py(s2 * 1.2))], BLUE, 1.5, "2 3"))
out.append(line([(px(0), py(0)), (px(0.3), py(top))], RED, 2.4))
out.append(line([(px(0.3), py(top)), (px(1.2), py(0))], BLUE, 2.4))
out.append(arrow(px(0.3), Y0 - 34, px(0.3), py(top) - 5))
out.append(text(px(0.3) + 7, Y0 - 24, "6 N at *x*′ = 0.3 m"))
out.append(dot(px(0.3), py(top)))
out.append(text(px(0.44), py(22), "*u*₁ ∝ *x*, zero at the left end", RED))
out.append(text(px(0.62), py(12.6), "*u*₂ ∝ *ℓ* - *x*,", BLUE))
out.append(text(px(0.62), py(15.2), "zero at the right end", BLUE))

# Right panel
px = lambda x: 386 + x / L * 256
for xs, color, dash in ((0.3, RED, ""), (0.6, BLUE, "7 4")):
    out.append(line([(px(0), py(0)), (px(xs), py(u(xs, xs))), (px(1.2), py(0))], color, 2.2, dash))
    out.append(arrow(px(xs), Y0 - 30, px(xs), Y0 - 3, color))
out.append(text(px(0.3), Y0 - 35, "load A", RED, "middle"))
out.append(text(px(0.6), Y0 - 35, "load B", BLUE, "middle"))
same = u(0.6, 0.3)
out.append(line([(px(0), py(same)), (px(0.6), py(same))], INK, 1, "2 3"))
out.append(dot(px(0.6), py(same), RED))
out.append(dot(px(0.3), py(same), BLUE, True))
out.append(text(px(0.68), py(22), f"both {same:.2f} mm"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
