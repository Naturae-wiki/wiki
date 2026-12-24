"""A body dropped from rest: positions at equal time steps, and the same distances as areas.

Left: positions every 0.5 s, with the distances fallen in successive steps in the ratio 1:3:5:7.
Right: the speed-time graph cut into equal triangles; each step holds 1, 3, 5, 7 of them.
Used by content/mechanics/kinematics/free-fall.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/free-fall-odd-numbers.py
"""
from math import hypot
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 318
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


G, DT, N = 9.81, 0.5, 4
Y0, S = 42, 12.2                # left: pixel row of the release point, pixels per metre
UNIT = 0.5 * G * DT**2          # distance fallen in the first step
COLORS = (RED, BLUE, GREEN, OCHRE)

text(130, 18, "positions every 0.5 s", "middle")
line([(130, Y0), (130, Y0 + S * UNIT * N * N)], INK, 0.7, "2 4")
for k in range(N + 1):
    y = Y0 + S * UNIT * k * k
    line([(72, y), (188, y)], INK, 0.5)
    dot(130, y, INK, 5)
    text(66, y + 4, f"{k * DT:.1f} s", "end")
    text(194, y + 4, f"{UNIT * k * k:.1f} m")
    if k:
        mid = Y0 + S * UNIT * (k * k + (k - 1)**2) / 2
        text(138, mid + (5 if k > 1 else 4), f"{2 * k - 1} {'unit' if k == 1 else 'units'}", color=COLORS[k - 1])

X0, YB, SX, SV = 320, 262, 145, 10.8   # right: origin, pixels per second and per m/s


def p(t, v):
    return X0 + SX * t, YB - SV * v


dv = G * DT
for k in range(N):                      # column k: 2k + 1 triangles of area UNIT
    c = COLORS[k]
    t0, t1 = k * DT, (k + 1) * DT
    a, b, c1, d = p(t0, 0), p(t1, 0), p(t1, dv * (k + 1)), p(t0, dv * k)
    pts = "L".join(f"{x:.1f} {y:.1f}" for x, y in (a, b, c1, d))
    out.append(f'<path d="M{pts}Z" fill="{c}" fill-opacity="0.16" stroke="none"/>')
    for j in range(k + 1):
        line([p(t0, dv * j), p(t1, dv * (j + 1))], c, 1)
        if j:
            line([p(t0, dv * j), p(t1, dv * j)], c, 1)
    line([p(t1, 0), p(t1, dv * (k + 1))], c, 1)
    text((a[0] + b[0]) / 2, YB + 32, f"{2 * k + 1}", "middle", c, 13)
    text(b[0], YB + 16, f"{t1:.1f}", "middle")
line([p(0, 0), p(2, 2 * G)], INK, 2)
line([p(0, 21), p(0, 0), p(2.08, 0)], INK, 1)
for v in (0, 5, 10, 15, 20):
    x, y = p(0, v)
    line([(x - 4, y), (x, y)])
    text(x - 7, y + 4, f"{v}", "end")
text(p(1.0, 0)[0] - 60, p(0, 14.5)[1], f"{it('v')} = {it('g')}{it('t')}", "middle")
text(X0 + 8, 24, f"speed {it('v')} (m/s)")
text(X0 + SX, YB + 46, f"triangles in each step; time {it('t')} (s) on the axis", "middle", size=11)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
