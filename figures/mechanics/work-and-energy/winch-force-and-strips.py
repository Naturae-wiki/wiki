"""A sled on a straight track is pulled by a rope of constant tension wound in by a winch
beside the track. Left: plan view, to scale, with the pull at three positions. Right: the
component of the pull along the track against the distance to go, and the work as an area.
Used by content/mechanics/work-and-energy/work-of-a-variable-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/winch-force-and-strips.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
T, D = 100.0, 3.0           # tension (N) and distance of the winch from the track (m)
A, B = 8.0, 2.0             # start and end: distance along the track to the point facing the winch
N = 6                       # number of strips

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow with a filled head."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by, h = x1 - size * ux, y1 - size * uy, size * 0.42
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {bx - h * uy:.1f},{by + h * ux:.1f} '
               f'{bx + h * uy:.1f},{by - h * ux:.1f}" fill="{color}"/>')



def along(x):
    """Component of the pull along the track, in newtons, at distance x from the facing point."""
    return T * x / hypot(x, D)


# --- Left: plan view, 33 px per metre, moving to the right ---
S, X0, Y0 = 32, 290, 205


def tx(x):
    return X0 - S * x


path(f"M{tx(8.6):.1f} {Y0}H{X0 + 14}", INK, 1.5)
wy = Y0 - S * D
path(f"M{X0} {Y0}V{wy:.1f}", INK, 1, ' stroke-dasharray="2 3"')
for x in (8, 5, 2):
    path(f"M{tx(x):.1f} {Y0}L{X0} {wy:.1f}", INK, 0.8, ' stroke-dasharray="6 3"')
for x in (8, 5, 2):
    r = hypot(x, D)
    ux, uy = x / r, -D / r
    arrow(tx(x), Y0, tx(x) + 50 * ux, Y0 + 50 * uy, RED, 2.2)
    path(f"M{tx(x):.1f} {Y0}h{50 * ux:.1f}", BLUE, 5, ' opacity="0.75"')
    dot(tx(x), Y0, INK, 5)
    text(tx(x), Y0 + 20, f"{x} m")
dot(X0, wy, INK, 6)
text(X0, wy - 12, "winch")
text(X0 + 5, Y0 - 40, "3 m", INK, "start")
text(X0, Y0 + 20, "0")
text(tx(8.5), 60, "pull of the rope, always 100 N", RED, "start")
text(tx(8.5), 78, "its part along the track", BLUE, "start")
arrow(tx(8), Y0 + 38, tx(2), Y0 + 38, INK, 1.2, 7)
text(tx(5), Y0 + 56, "motion of the sled")

# --- Right: force along the track against distance still to go ---
PX, PY, SX, SY = 392, 250, 27.5, 1.9


def gx(x):
    return PX + SX * (9 - x)


def gy(f):
    return PY - SY * f


w = (A - B) / N
total = 0.0
for i in range(N):
    left = A - i * w
    f = along(left - w / 2)
    total += f * w
    out.append(f'<rect x="{gx(left):.1f}" y="{gy(f):.1f}" width="{SX * w:.1f}" height="{SY * f:.1f}" '
               f'fill="{BLUE}" fill-opacity="0.22" stroke="{BLUE}" stroke-width="0.8"/>')
exact = T * (hypot(A, D) - hypot(B, D))
path(f"M{PX} 40V{PY}H{gx(0) + 6:.1f}")
path("".join(f"M{gx(x):.1f} {PY}v4" for x in range(0, 9, 2)) +
     "".join(f"M{PX} {gy(f):.1f}h-4" for f in range(0, 101, 25)))
for x in range(0, 9, 2):
    text(gx(x), PY + 17, str(x))
for f in range(0, 101, 25):
    text(PX - 8, gy(f) + 4, str(f), INK, "end")
path(curve([(gx(8.8 - 0.2 * i), gy(along(8.8 - 0.2 * i))) for i in range(45)]), RED, 2.2)
out.append(f'<rect x="{gx(5) - 60:.1f}" y="{gy(48):.1f}" width="120" height="42" fill="#fff" fill-opacity="0.85"/>')
text(gx(5), gy(40), f"area = {exact:.0f} J", BLUE)
text(gx(5), gy(30), f"six strips: {total:.0f} J", BLUE)
text(gx(4.5), PY + 36, f"distance {it('x')} still to go (m)")
text(0, 0, "force along the track (N)", INK, "middle", f' transform="translate(352 {gy(50):.0f}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
