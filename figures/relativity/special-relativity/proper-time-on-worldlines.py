"""Proper time along straight and bent world lines.

Left: a clock moving at 0.6 c in S, with its ticks, and the lines of equal time of both frames.
Each frame finds that the other's clock has advanced by 0.8 of its own time. Right: a return trip
at 0.8 c to a star 4 light years away; dots mark each year of proper time (10 at home, 6 on board).
Used by content/relativity/special-relativity/time-dilation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/proper-time-on-worldlines.py
"""
from math import hypot, sqrt
from pathlib import Path

W, H = 660, 380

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


def gamma(b):
    return 1 / sqrt(1 - b * b)


out = []
# --- Left: reciprocity. Units: ticks of proper time, 52 px each. ---
B, G = 0.6, gamma(0.6)
X0, Y0, U = 60, 320, 52


def p(x, ct):
    return X0 + U * x, Y0 - U * ct


out.append(text(170, 22, f'Two clocks, v = 0.6 c'))
out.append(arrow(*p(0, 0), *p(4.6, 0), w=1.2) + arrow(*p(0, 0), *p(0, 5.5), w=1.2))
out.append(text(p(4.3, 0)[0], Y0 + 20, f'position x in S', anchor="end"))
out.append(text(X0 + 8, p(0, 5.4)[1], f'ct in S', anchor="start"))
out.append(line([p(0, 0), p(B * 5.4, 5.4)], BLUE, 2.2))
for n in range(1, 6):
    out.append(dot(*p(0, n), INK, 4) + text(X0 - 10, p(0, n)[1] + 5, n, anchor="end"))
for n in range(1, 5):
    x, y = p(G * B * n, G * n)
    out.append(dot(x, y, BLUE, 4))
    out.append(text(x + 10, y + 6, n, BLUE, "start"))
# simultaneous in S with the moving clock's tick 4: ct = 5
out.append(line([p(0, 5), p(3, 5)], INK, 1.5, "2 4"))
# simultaneous in S' with the same tick: ct = 5 + B (x - 3) -> 3.2 at x = 0
out.append(line([p(0, 5 - B * 3), p(3, 5)], RED, 1.5, "8 4"))
out.append(text(*p(1.95, 5.12), "same time in S"))
out.append(f'<text transform="translate({p(0.25, 3.5)[0]:.1f} {p(0.25, 3.5)[1]:.1f}) rotate(-31)" '
           f'fill="{RED}" font-size="13">same time in S′</text>')
out.append(text(*p(0.12, 3.02), "3.2", RED, "start"))

# --- Right: the return trip. Units: years and light years, 28 px each. ---
B, G = 0.8, gamma(0.8)
X0, Y0, U = 430, 320, 28
out.append(text(520, 22, f'Return trip at 0.8 c'))
out.append(arrow(*p(0, 0), *p(6.5, 0), w=1.2))
out.append(text(p(6.5, 0)[0], Y0 + 20, 'distance (light years)', anchor="end"))
out.append(line([p(0, 0), p(0, 10)], INK, 2.2))
out.append(line([p(0, 0), p(4, 5), p(0, 10)], BLUE, 2.2))
for n in range(11):
    out.append(dot(*p(0, n), INK, 3.6))
    if n % 2 == 0:
        out.append(text(X0 - 10, p(0, n)[1] + 5, n, anchor="end"))
for n in range(1, 6):
    ct = G * n
    x, y = p(B * ct if ct <= 5 else 8 - B * ct, ct)
    out.append(dot(x, y, BLUE, 3.6) + text(x + 10, y + 5, n, BLUE, "start"))
out.append(text(*p(0.5, 9.95), "6", BLUE, "start"))
out.append(text(p(4, 5)[0] + 26, p(4, 5)[1] - 8, "turning", BLUE, "start"))
out.append(text(p(4, 5)[0] + 26, p(4, 5)[1] + 8, "point", BLUE, "start"))
out.append(f'<text transform="translate(392 180) rotate(-90)" text-anchor="middle" font-size="13">'
           f'time at home (years)</text>')
out.append(text(330, 366, "Dots: ticks of proper time. Black: clock at rest in S. Blue: moving clock."))
write(out)
