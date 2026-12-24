"""Two Minkowski diagrams for a frame S' that moves at 0.6 c along x.

Left: axes ct' and x' on the axes of S, the hyperbolas of unit interval that set the scale on
them, and the coordinates of one event read along lines parallel to each pair of axes.
Right: radio signals exchanged by a station (x = 0) and a ship at 0.6 c: sent at 10 min of ship
time, received and answered at 20 min of station time, received at 40 min of ship time.
All positions are computed from the Lorentz transformation.
Used by content/relativity/special-relativity/minkowski-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/minkowski-axes-and-radio-exchange.py
"""
from math import cosh, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 400
B = 0.6
G = 1 / sqrt(1 - B * B)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def path(pts, color, width=1.5, dash="", arrow=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = sqrt((x1 - x0)**2 + (y1 - y0)**2)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        a = f"{x1 - 9 * ux - 4 * uy:.1f},{y1 - 9 * uy + 4 * ux:.1f}"
        b = f"{x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}"
        head = f'<polygon points="{x1:.1f},{y1:.1f} {a} {b}" fill="{color}"/>'
    else:
        head = ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>' + head


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def dot(p, color=INK):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


# --- Left: axes, hyperbolas, event E ---
def p(x, ct):
    return 40 + 88 * x, 352 - 88 * ct


M = 3.3
out += [path([p(0, 0), p(M, 0)], INK, 1.5, arrow=True), path([p(0, 0), p(0, M + .2)], INK, 1.5, arrow=True)]
out.append(path([p(0, 0), p(M, M)], OCHRE, 4))
out.append(path([p(0, 0), p(B * M, M)], BLUE, 2.4, arrow=True))
out.append(path([p(0, 0), p(M, B * M)], BLUE, 2.4, arrow=True))
fan = [i * 1.85 / 24 for i in range(25)]
out.append(path([p(sinh(u), cosh(u)) for u in fan], RED, 1.5, "2 3"))
out.append(path([p(cosh(u), sinh(u)) for u in fan], RED, 1.5, "2 3"))
out += [dot(p(0, 1), RED), dot(p(1, 0), RED), dot(p(G * B, G), RED), dot(p(G, G * B), RED)]
xe, cte = 2.6, 2.2                                       # the event
cp, xp = G * (cte - B * xe), G * (xe - B * cte)           # its coordinates in S'
out.append(path([p(xe, cte), p(xe, 0)], INK, 1.2, "7 4"))
out.append(path([p(xe, cte), p(0, cte)], INK, 1.2, "7 4"))
out.append(path([p(xe, cte), p(G * B * cp, G * cp)], BLUE, 1.5, "7 4"))
out.append(path([p(xe, cte), p(G * xp, G * B * xp)], BLUE, 1.5, "7 4"))
out.append(dot(p(xe, cte)))
ex, ey = p(xe, cte)
out.append(text(ex + 9, ey - 7, "E", anchor="start"))
x, y = p(M, 0)
out.append(text(x - 2, y + 19, it("x")))
x, y = p(0, M)
out.append(text(x - 17, y - 2, it("ct")))
x, y = p(B * M, M)
out.append(text(x - 14, y + 2, it("ct′"), BLUE))
x, y = p(M, B * M)
out.append(text(x - 2, y + 22, it("x′"), BLUE))
x, y = p(M, M)
out.append(text(x - 14, y - 6, "light"))
out += [text(p(0, 1)[0] - 13, p(0, 1)[1] + 5, "1"), text(p(1, 0)[0], p(1, 0)[1] + 19, "1")]
x, y = p(G * B, G)
out.append(text(x - 9, y - 9, "1", BLUE))
x, y = p(G, G * B)
out.append(text(x + 13, y + 14, "1", BLUE))


# --- Right: radio exchange ---
def q(x, t):
    return 402 + 5.9 * x, 352 - 5.9 * t


out += [path([q(0, 0), q(38, 0)], INK, 1.5, arrow=True), path([q(0, 0), q(0, 56)], INK, 2.4, arrow=True)]
out.append(path([q(0, 0), q(B * 56, 56)], BLUE, 2.4, arrow=True))
send = (G * B * 10, G * 10)                               # ship event at 10 min of ship time
t2 = send[1] + send[0]                                    # reception at the station
t3 = t2 / (1 - B)                                         # reception on the ship
back = (B * t3, t3)
out.append(path([q(*send), q(0, t2)], OCHRE, 3, "9 4", arrow=True))
out.append(path([q(0, t2), q(*back)], OCHRE, 3, "9 4", arrow=True))
for t in range(10, 51, 10):
    out.append(path([q(-.8, t), q(.8, t)], INK, 1.5))
    out.append(text(q(0, t)[0] - 10, q(0, t)[1] + 5, str(t), anchor="end"))
for tau in range(10, 41, 10):
    out.append(dot(q(G * B * tau, G * tau), BLUE))
    x, y = q(G * B * tau, G * tau)
    out.append(text(x + 10, y + 8, str(tau), BLUE, "start"))
out.append(dot(q(0, t2)))
out.append(text(*q(19, -5.4), "distance (light-minutes)"))
x, y = q(0, 29)
out.append(f'<text transform="translate({x - 36:.1f} {y:.1f}) rotate(-90)" text-anchor="middle">'
           f"station time (min)</text>")
x, y = q(24, 26)
out += [text(x, y, "ship time", BLUE, "start"), text(x, y + 17, "(min)", BLUE, "start")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
