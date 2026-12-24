"""Net work as area under F(x), and the kinetic energy it produces.

A 2.0 kg cart enters at x = 0 with speed 1.0 m/s and feels the net force F = 12 - 4x (newtons,
x in metres). Top: the force, with positive and negative work shaded. Bottom: the kinetic energy.
Used by content/mechanics/work-and-energy/work-energy-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/force-area-and-kinetic-energy.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 400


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
M, V0 = 2.0, 1.0


def force(x):
    return 12 - 4 * x


def kinetic(x):
    return 0.5 * M * V0 ** 2 + 12 * x - 2 * x * x


def px(x):
    return 80 + 94 * x


def fy(f):
    """Top plot: force -> pixel row."""
    return 120 - 7.5 * f


def ky(k):
    """Bottom plot: kinetic energy -> pixel row."""
    return 350 - 6.3 * k


# --- Top: force and areas ---
for a, b, color in [(0, 3, GREEN), (3, 5, RED)]:
    out.append(f'<polygon points="{px(a):.0f},{fy(0):.1f} {px(a):.0f},{fy(force(a)):.1f} {px(b):.0f},'
               f'{fy(force(b)):.1f} {px(b):.0f},{fy(0):.1f}" fill="{color}" fill-opacity="0.22"/>')
out.append(line(f"M{px(0)} {fy(force(0)):.1f}L{px(5)} {fy(force(5)):.1f}", INK, 2))
out.append(line(f"M{px(0)} 20V{fy(-9):.1f}M{px(0)} {fy(0)}H{px(5.4):.0f}"
                + "".join(f"M{px(0)} {fy(f):.1f}h-4" for f in (-8, -4, 0, 4, 8, 12))))
for f in (-8, -4, 0, 4, 8, 12):
    out.append(text(px(0) - 8, fy(f) + 4, str(f).replace("-", "−"), INK, "end"))
out.append(text(px(0.95), fy(3), "work +18 J", GREEN))
out.append(text(px(4.45), fy(0) - 8, "work −8 J", RED))
out.append(text(px(1.75), fy(7.3), f"{it('F')} = 12 − 4{it('x')}", INK, "start"))
out.append(f'<text transform="translate(28 105) rotate(-90)" text-anchor="middle">net force {it("F")} (N)</text>')

# --- Bottom: kinetic energy ---
curve = " ".join(f"{px(i / 5):.1f},{ky(kinetic(i / 5)):.1f}" for i in range(26))
out.append(f'<polyline points="{curve}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
out.append(line(f"M{px(0)} 218V{ky(0)}H{px(5.4):.0f}" + "".join(f"M{px(x)} {ky(0)}v4" for x in range(6))
                + "".join(f"M{px(0)} {ky(k):.1f}h-4" for k in (0, 5, 10, 15, 20))))
for k in (0, 5, 10, 15, 20):
    out.append(text(px(0) - 8, ky(k) + 4, k, INK, "end"))
for x in range(6):
    out.append(text(px(x), ky(0) + 17, x))
for x in (3, 5):
    out.append(line(f"M{px(x)} {fy(max(0, force(x))):.1f}V{ky(0)}", INK, 1, ' stroke-dasharray="3 4"'))
for x, dx, dy, anchor in [(0, 30, -3, "start"), (3, 8, -9, "start"), (5, 10, -2, "start")]:
    k = kinetic(x)
    out.append(f'<circle cx="{px(x)}" cy="{ky(k):.1f}" r="4.5" fill="{BLUE}"/>')
    out.append(text(px(x) + dx, ky(k) + dy, f"{k:.0f} J, {(2 * k / M) ** 0.5:.1f} m/s", BLUE, anchor))
out.append(text(px(2.7), 388, f"position {it('x')} (m)"))
out.append(f'<text transform="translate(28 285) rotate(-90)" text-anchor="middle">'
           f'kinetic energy {it("K")} (J)</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
