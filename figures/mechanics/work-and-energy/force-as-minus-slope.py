"""The force is minus the slope of the potential energy, whatever the value of U.

Top: U = U0 x^2/(x^2 + a^2) with U0 = 4 J and a = 0.5 m, its tangents at x = 0.5 m and 1.5 m, and
the same curve raised by 1 J (dashed). Bottom: the force -dU/dx, identical for both curves.
Used by content/mechanics/work-and-energy/force-and-potential-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/force-as-minus-slope.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 420


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def curve(points, color=INK, width=2.0, extra=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, extra)


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by, half = x1 - size * ux, y1 - size * uy, 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
U0, A = 4.0, 0.5
X0, X1, XM = 70, 630, 2.2


def u(x):
    return U0 * x * x / (x * x + A * A)


def f(x):
    """Minus the derivative of u."""
    return -2 * U0 * A * A * x / (x * x + A * A) ** 2


def px(x):
    return X0 + (x + XM) / (2 * XM) * (X1 - X0)


def py(v):
    """Energy in joules -> pixel row of the upper plot."""
    return 210 - 35 * v


def qy(v):
    """Force in newtons -> pixel row of the lower plot."""
    return 310 - 10.5 * v


XS = [i * XM / 60 for i in range(-60, 61)]
# --- Axes ---
out.append(line(f"M{X0} 22V{py(0):.1f}H{X1}M{X0} 242V376"))
out.append(line(f"M{X0} {qy(0):.1f}H{X1}"))
for e in range(6):
    out.append(line(f"M{X0} {py(e):.1f}h-4") + text(X0 - 8, py(e) + 4, e, INK, "end"))
for n in (-5, 0, 5):
    out.append(line(f"M{X0} {qy(n):.1f}h-4") + text(X0 - 8, qy(n) + 4, str(n).replace("-", "−"), INK, "end"))
for x in (-2, -1, 0, 1, 2):
    out.append(line(f"M{px(x):.1f} {py(0):.1f}v4M{px(x):.1f} 376v4"))
    out.append(text(px(x), 394, str(x).replace("-", "−")))
out.append(line(f"M{X0} 376H{X1}"))
out.append(text(px(0), 412, f"position {it('x')} (m)"))
out.append(text(0, 0, f"{it('U')} (J)", INK, "middle", ' transform="translate(30 116) rotate(-90)"'))
out.append(text(0, 0, f"{it('F')} (N)", INK, "middle", ' transform="translate(30 310) rotate(-90)"'))

# --- Curves ---
out.append(curve([(px(x), py(u(x) + 1)) for x in XS[::2]], INK, 1.2, ' stroke-dasharray="5 4"'))
out.append(curve([(px(x), py(u(x))) for x in XS], BLUE, 2.4))
out.append(curve([(px(x), qy(f(x))) for x in XS], RED, 2.4))
out.append(text(px(-2.1), py(4.72) - 6, f"{it('U')} + 1 J: same slopes, same force", INK, "start"))
out.append(text(px(-1.95), py(3.05), f"{it('U')}", BLUE, "start"))

# --- Two points: steep but low, high but nearly flat ---
for x, half, color, kind in ((0.5, 0.24, OCHRE, "circle"), (1.5, 0.45, GREEN, "square")):
    s = -f(x)
    out.append(line(f"M{px(x):.1f} {py(u(x)):.1f}V{qy(f(x)):.1f}", color, 1, ' stroke-dasharray="2 4"'))
    out.append(line(f"M{px(x - half):.1f} {py(u(x) - s * half):.1f}L{px(x + half):.1f} {py(u(x) + s * half):.1f}",
                    color, 3))
    for yy in (py(u(x)), qy(f(x))):
        if kind == "circle":
            out.append(f'<circle cx="{px(x):.1f}" cy="{yy:.1f}" r="5" fill="{color}"/>')
        else:
            out.append(f'<rect x="{px(x) - 4.5:.1f}" y="{yy - 4.5:.1f}" width="9" height="9" fill="{color}"/>')
out.append(text(px(0.5) + 14, py(1.75), f"{it('U')} = 2 J", OCHRE, "start"))
out.append(text(px(0.5) + 14, py(1.75) + 16, "slope 4 J/m", OCHRE, "start"))
out.append(text(px(1.5) + 10, py(2.85), f"{it('U')} = 3.6 J", GREEN, "start"))
out.append(text(px(1.5) + 10, py(2.85) + 16, "slope 0.48 J/m", GREEN, "start"))
out.append(text(px(0.5) + 12, qy(-4) + 8, f"{it('F')} = −4 N", OCHRE, "start"))
out.append(text(px(1.5), qy(-0.48) + 20, f"{it('F')} = −0.48 N", GREEN))
out.append(text(px(-1.4), qy(4.4), "slope falls:", RED) + text(px(-1.4), qy(4.4) + 15, "force to the right", RED))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
