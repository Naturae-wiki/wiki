"""Motion of a 2 kg body with U(x) = 3x - x^3 (joules, x in metres). Top: the potential energy and
two values of the total energy, with the allowed regions drawn thick. Bottom: the velocity at
each position, v = +-sqrt(2(E - U)/m), aligned with the plot above.
Used by content/mechanics/work-and-energy/energy-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/well-barrier-and-speed.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 480
M = 2.0                     # mass, kg
XMIN, XMAX = -2.5, 2.7
R3 = sqrt(3)                # turning points for E = 0: -R3, 0, R3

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



def u(x):
    return 3 * x - x ** 3


def speed(x, e):
    return sqrt(max(0.0, 2 * (e - u(x)) / M))


def px(x):
    return 60 + (x - XMIN) / (XMAX - XMIN) * 560


def uy(e):
    return 140 - 25 * e


def vy(v):
    return 370 - 20 * v


def root(e):
    """Leftmost turning point, by bisection."""
    a, b = -3.0, -1.0       # u(a) > e > u(b)
    for _ in range(60):
        c = (a + b) / 2
        a, b = (c, b) if u(c) > e else (a, c)
    return a


X3 = root(3.0)

# --- Allowed and forbidden regions for E = 0 ---
for a, b in ((-R3, 0.0), (R3, XMAX)):
    out.append(f'<rect x="{px(a):.1f}" y="40" width="{px(b) - px(a):.1f}" height="410" fill="{BLUE}" '
               f'fill-opacity="0.09"/>')
text(px(-R3 / 2), 32, f"allowed for {it('E')} = 0", BLUE)
text(px(R3 / 2), 32, f"forbidden for {it('E')} = 0", INK)
text(px(2.2), 32, "allowed", BLUE)

# --- Top: potential energy ---
path(f"M{px(XMIN):.1f} 40V230")
path("".join(f"M{px(XMIN):.1f} {uy(e)}h-4" for e in range(-3, 5)))
for e in range(-3, 5):
    text(px(XMIN) - 8, uy(e) + 4, str(e).replace("-", "−"), INK, "end")
text(0, 0, "energy (J)", INK, "middle", ' transform="translate(20 140) rotate(-90)"')
xs = [-2.21 + 0.07 * i for i in range(64)]
path(curve([(px(x), uy(u(x))) for x in xs]), INK, 2.4)
path(f"M{px(XMIN):.1f} {uy(0)}H{px(XMAX):.1f}", BLUE, 0.9, ' stroke-dasharray="3 3"')
path(f"M{px(-R3):.1f} {uy(0)}H{px(0):.1f}M{px(R3):.1f} {uy(0)}H{px(XMAX):.1f}", BLUE, 3)
path(f"M{px(X3):.1f} {uy(3)}H{px(XMAX):.1f}", RED, 2.4, ' stroke-dasharray="9 4"')
text(px(XMAX) - 4, uy(3) + 16, f"{it('E')} = 3 J", RED, "end")
text(px(XMAX) - 4, uy(0) - 8, f"{it('E')} = 0", BLUE, "end")
text(px(1) + 2, uy(2) - 8, "hill")
text(px(-1), uy(-2) + 18, "well")
text(px(2.15) + 10, uy(-3) + 5, f"{it('U')}({it('x')})", INK, "start")
yk = uy(-2)
path(f"M{px(-1):.1f} {yk - 3:.1f}V{uy(0) + 4}m-4 7l4 -7l4 7", GREEN, 1.6)
text(px(-1) + 7, uy(-1) + 4, f"{it('K')} = 2 J", GREEN, "start")

# --- Bottom: velocity ---
path(f"M{px(XMIN):.1f} 290V450H{px(XMAX):.1f}")
path(f"M{px(XMIN):.1f} {vy(0)}H{px(XMAX):.1f}", INK, 0.8)
path("".join(f"M{px(XMIN):.1f} {vy(v)}h-4" for v in range(-3, 4)) + "".join(f"M{px(x):.1f} 450v4" for x in range(-2, 3)))
for v in range(-3, 4):
    text(px(XMIN) - 8, vy(v) + 4, str(v).replace("-", "−"), INK, "end")
for x in range(-2, 3):
    text(px(x), 467, str(x).replace("-", "−"))
text(px(2.45), 467, f"{it('x')} (m)")
text(0, 0, "velocity (m/s)", INK, "middle", ' transform="translate(20 370) rotate(-90)"')


def orbit(xs, e):
    """Upper branch forwards, lower branch backwards."""
    return [(px(x), vy(speed(x, e))) for x in xs], [(px(x), vy(-speed(x, e))) for x in reversed(xs)]


# parametrise so that points crowd near the turning points, where the curves are vertical
well = [-R3 + R3 * (i / 24) ** 2 * (3 - 2 * i / 24) for i in range(25)]
up, down = orbit(well, 0.0)
path(curve(up + down) + "Z", BLUE, 2.4)
right = [XMAX - (XMAX - R3) * (1 - (i / 14) ** 2) for i in range(15)]
up, down = orbit(right, 0.0)
path(curve(down + up), BLUE, 2.4)
over = [X3 + (XMAX - X3) * (i / 36) ** 2 for i in range(37)]
up, down = orbit(over, 3.0)
path(curve(down + up), RED, 2, ' stroke-dasharray="9 4"')


def head(x, v, sign, color):
    """Arrowhead showing the direction of travel."""
    out.append(f'<polygon points="{px(x) + 6 * sign:.1f},{vy(v):.1f} {px(x) - 5 * sign:.1f},{vy(v) - 5:.1f} '
               f'{px(x) - 5 * sign:.1f},{vy(v) + 5:.1f}" fill="{color}"/>')


for s in (1, -1):
    head(-1, s * speed(-1, 0), s, BLUE)
    head(-1, s * speed(-1, 3), s, RED)
    head(1, s * speed(1, 3), s, RED)
for x in (-R3, 0, R3):
    path(f"M{px(x):.1f} {uy(0)}V{vy(0)}", INK, 0.9, ' stroke-dasharray="2 3"')
    dot(px(x), uy(0))
    dot(px(x), vy(0))
text(px(-R3) + 5, 262, "−1.73 m", INK, "start")
text(px(0) + 5, 262, "0", INK, "start")
text(px(R3) + 5, 262, "1.73 m", INK, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
