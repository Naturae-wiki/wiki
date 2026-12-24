"""A long thin rod heated at a point, cooled along its sides: -kA u'' + hP u = q.

Left: steady temperature rise for 5 W released at x' = 0, which is 5 W times the Green's function
exp(-kappa |x - x'|) / (2 kappa kA). Right: three point heaters (dashed) and their sum (solid).
Used by content/differential-equations/greens-functions/greens-functions-for-differential-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/greens-functions/point-response-and-superposition.py
"""
from math import exp, hypot, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290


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

# Aluminium rod: conductivity k, radius a, heat-transfer coefficient h.
k, a, h = 237.0, 0.005, 10.0
kA, hP = k * pi * a * a, h * 2 * pi * a
kappa = sqrt(hP / kA)                      # 1/m
HEATERS = [(-0.45, 3.0, RED, "7 4"), (0.05, 5.0, BLUE, "2 3"), (0.5, 2.0, GREEN, "9 3 2 3")]
Y0, Y1, U_MAX = 240, 40, 45.0


def G(x, xs):
    """Green's function in K/W."""
    return exp(-kappa * abs(x - xs)) / (2 * kappa * kA)


def py(u):
    return Y0 - u / U_MAX * (Y0 - Y1)


def curve(px, f, kinks):
    """Sample f on [-1, 1], including the kinks exactly."""
    xs = sorted({i / 25 for i in range(-25, 26)} | set(kinks))
    return [(px(x), py(f(x))) for x in xs]


for left, title in ((48, "One source: 5 W at *x*′ = 0"), (384, "Three sources: responses add")):
    px = lambda x, left=left: left + (x + 1) / 2 * 262
    out.append(line([(left, Y1 - 6), (left, Y0), (left + 262, Y0)]))
    for x in (-1, -0.5, 0, 0.5, 1):
        out.append(line([(px(x), Y0), (px(x), Y0 + 4)]))
        out.append(text(px(x), Y0 + 17, f"{x:g}", anchor="middle"))
    for u in (0, 10, 20, 30, 40):
        out.append(line([(left - 4, py(u)), (left, py(u))]))
        out.append(text(left - 7, py(u) + 4, f"{u}", anchor="end"))
    out.append(text(left + 131, Y0 + 38, "position *x* (m)", anchor="middle"))
    out.append(text(left + 131, 16, title, anchor="middle", size=13))
out.append(f'<text transform="translate(14 140) rotate(-90)" text-anchor="middle">temperature rise (K)</text>')

# Left panel
px = lambda x: 48 + (x + 1) / 2 * 262
u0, d = 5 * G(0, 0), 1 / kappa
out.append(line(curve(px, lambda x: 5 * G(x, 0), [0]), BLUE, 2))
out.append(arrow(px(0), Y0 - 4, px(0), Y0 - 40, RED))
out.append(text(px(0) - 8, Y0 - 12, "source", RED, "end"))
out.append(dot(px(0), py(u0), BLUE))
out.append(text(px(0) + 10, py(u0) + 2, f"kink, {u0:.1f} K", BLUE))
out.append(dot(px(d), py(u0 / exp(1)), BLUE, True))
out.append(line([(px(0), py(u0 / exp(1))), (px(d) - 5, py(u0 / exp(1)))], INK, 1, "3 3"))
out.append(text(px(d) + 9, py(u0 / exp(1)) - 4, f"÷ e at {100 * d:.0f} cm"))

# Right panel
px = lambda x: 384 + (x + 1) / 2 * 262
for xs, P, color, dash in HEATERS:
    out.append(line(curve(px, lambda x: P * G(x, xs), [xs]), color, 1.6, dash))
    out.append(arrow(px(xs), Y0 - 4, px(xs), Y0 - 4 - 7 * P, color))
    
total = lambda x: sum(P * G(x, xs) for xs, P, *_ in HEATERS)
out.append(line(curve(px, total, [s[0] for s in HEATERS]), INK, 2.2))
for xs, P, color, _ in HEATERS:
    out.append(text(px(xs), py(total(xs)) - 8, f"{P:g} W", color, "middle"))
out.append(text(px(0.2), py(31), "sum (solid)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
