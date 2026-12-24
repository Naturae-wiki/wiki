"""Two carts that meet through a light spring bumper, in one dimension.

Cart 1 (1.0 kg, 2.0 m/s) hits cart 2 (3.0 kg, at rest). Left: the forces on the two carts, mirror
images at every instant. Right: the momenta, whose sum does not change.
Used by content/mechanics/newtonian-dynamics/momentum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/momentum-exchange.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def line(d, color=INK, width=1.0, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>'


def poly(points, color=INK, width=2.0, dash=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color=INK, width=2.0, dash=""):
    """Arrow from (x, y) with components (dx, dy) in pixels; dy > 0 points down."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    bx, by = x + dx - 9 * ux, y + dy - 9 * uy
    head = f"{x + dx:.1f},{y + dy:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} {bx + 4 * uy:.1f},{by - 4 * ux:.1f}"
    return (line(f"M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
            + f'<polygon points="{head}" fill="{color}"/>')


def dot(x, y, color=INK, r=5.0, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

M1, M2, V0, TAU = 1.0, 3.0, 2.0, 0.100          # kg, kg, m/s, s (duration of the contact)
MU = M1 * M2 / (M1 + M2)                        # reduced mass
F_MAX = MU * V0 * pi / TAU                      # peak force of the spring, N
T0, T1 = -0.05, 0.15                            # time window, s


def force2(t):
    """Force on cart 2."""
    return F_MAX * sin(pi * t / TAU) if 0 <= t <= TAU else 0.0


def p2(t):
    """Momentum of cart 2: the time integral of the force on it."""
    t = min(max(t, 0.0), TAU)
    return MU * V0 * (1 - cos(pi * t / TAU))


def panel(x0, title, lo, hi, ticks, unit):
    """Axes of one plot; returns the functions t -> column and value -> row."""
    def px(t):
        return x0 + (t - T0) / (T1 - T0) * 215

    def py(v):
        return 250 - (v - lo) / (hi - lo) * 200
    out.append(line(f"M{x0} 42V250H{x0 + 215}"))
    out.append(line(f"M{x0} {py(0):.1f}H{x0 + 215}", INK, 0.6, "2 3"))
    for v in ticks:
        out.append(line(f"M{x0} {py(v):.1f}h-4"))
        out.append(text(x0 - 7, py(v) + 4, str(v).replace("-", "−"), anchor="end"))
    for ms in (0, 50, 100):
        out.append(line(f"M{px(ms / 1000):.1f} 250v4"))
        out.append(text(px(ms / 1000), 267, str(ms), anchor="middle"))
    out.append(text(x0 + 107, 288, "time (ms)", anchor="middle"))
    out.append(text(x0 + 107, 18, title, anchor="middle"))
    out.append(text(x0 - 4, 34, unit, anchor="middle"))
    return px, py


times = [T0 + i * (T1 - T0) / 60 for i in range(61)]
px, py = panel(48, "force on each cart", -60, 60, (-50, 0, 50), "N")
out.append(poly([(px(t), py(-force2(t))) for t in times], RED, 2.2))
out.append(poly([(px(t), py(force2(t))) for t in times], BLUE, 2.2, "7 4"))
out.append(text(px(0.092), py(38), "on cart 2", BLUE))
out.append(text(px(0.092), py(-42), "on cart 1", RED))
px, py = panel(375, "momentum", -1.5, 3.5, (-1, 0, 1, 2, 3), "kg m/s")
out.append(poly([(px(t), py(M1 * V0 - p2(t))) for t in times], RED, 2.2))
out.append(poly([(px(t), py(p2(t))) for t in times], BLUE, 2.2, "7 4"))
out.append(poly([(px(T0), py(2)), (px(T1), py(2))], INK, 2.6, "2 3"))
out.append(text(px(T1) + 5, py(3) + 4, "cart 2", BLUE))
out.append(text(px(T1) + 5, py(2) + 4, "total"))
out.append(text(px(T1) + 5, py(-1) + 4, "cart 1", RED))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
