"""A body at rest breaks into three fragments.

Left: the momenta of the fragments as they fly apart. Right: the same three vectors placed tip to
tail close into a triangle, because the total momentum is still zero.
Used by content/mechanics/newtonian-dynamics/conservation-of-momentum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/momentum-three-fragments.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript; the next text returns to the baseline with up()."""
    return f'<tspan dy="3" font-size="10">{s}</tspan>'


def up(s):
    return f'<tspan dy="-3">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 8 * cos(a), y1 - 8 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{px:.1f},{py:.1f}" for px, py in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}/><polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="none">']
S = 15.0                                         # pixels per kg m/s
P = [(6.0, 0.0), (0.0, 8.0)]                     # momenta of fragments 1 and 2, kg m/s
P.append((-P[0][0] - P[1][0], -P[0][1] - P[1][1]))   # fragment 3 closes the balance
M = [2.0, 1.0, 2.5]
STYLE = [(BLUE, ""), (GREEN, "7 4"), (RED, "2.5 3")]

# Left panel: all vectors start at the point of the break-up.
X, Y = 165, 165
out.append(text(X, 18, "The fragments fly apart", anchor="middle"))
out.append(f'<circle cx="{X}" cy="{Y}" r="17" stroke="{INK}" stroke-dasharray="2 3"/>')
for (px, py), m, (c, d) in zip(P, M, STYLE):
    r = hypot(px, py)
    ux, uy = px / r, -py / r
    out.append(arrow(X + 24 * ux, Y + 24 * uy, X + (24 + S * r * 0.72) * ux,
                     Y + (24 + S * r * 0.72) * uy, c, dash=d))
    out.append(f'<circle cx="{X + 13 * ux:.1f}" cy="{Y + 13 * uy:.1f}" r="{5.2 * m ** (1 / 3):.1f}" fill="{c}"/>')
out.append(text(X + 62, Y + 20, "1:  2.0 kg", BLUE))
out.append(text(X + 62, Y + 35, "3.0 m/s", BLUE))
out.append(text(X + 10, 68, "2:  1.0 kg", GREEN))
out.append(text(X + 10, 83, "8.0 m/s", GREEN))
out.append(text(X - 40, Y + 84, "3:  2.5 kg", RED))
out.append(text(X - 40, Y + 99, "4.0 m/s", RED))

# Right panel: tip to tail.
x, y = 430, 235
out.append(text(475, 18, "Momenta tip to tail: the sum is zero", anchor="middle"))
start = (x, y)
S2 = 20.0
for (px, py), (c, d) in zip(P, STYLE):
    out.append(arrow(x, y, x + S2 * px, y - S2 * py, c, 2.6, d))
    x, y = x + S2 * px, y - S2 * py
assert hypot(x - start[0], y - start[1]) < 1e-9
out.append(f'<circle cx="{start[0]}" cy="{start[1]}" r="3.5" fill="{INK}"/>')
out.append(f'<path d="M{start[0] + 108} {start[1]}v-12h12" stroke="{INK}"/>')


def mom(i, p):
    return it("p") + sub(i) + up(f" = {p:g} kg m/s")


out.append(text(start[0] + 60, start[1] + 20, mom(1, hypot(*P[0])), BLUE, "middle"))
out.append(text(start[0] + 128, start[1] - 80, mom(2, hypot(*P[1])), GREEN))
out.append(text(start[0] + 48, start[1] - 96, mom(3, hypot(*P[2])), RED, "end"))
out.append(text(start[0] - 6, start[1] + 38, "start = end", INK, "middle"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
