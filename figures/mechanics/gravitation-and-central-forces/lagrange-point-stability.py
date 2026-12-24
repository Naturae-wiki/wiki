"""Motion near Lagrange points, integrated numerically in the rotating frame.

Left: Sun-Jupiter system; a body released at rest 15 degrees ahead of L4 circulates slowly round it.
Right: distance from the equilibrium point for a body released 0.001 of the separation away.
Used by content/mechanics/gravitation-and-central-forces/lagrange-points.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/lagrange-point-stability.py
"""
from math import cos, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s, sub=""):
    """Italic symbol, with an optional subscript (then the last thing in the label)."""
    low = f'<tspan dy="4" font-size="11">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>')


def poly(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.8, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    path(poly([(x0, y0), (bx, by)]), color, width, dash)
    out.append(f'<path d="{poly([(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)], True)}" fill="{color}"/>')

def deriv(s, mu):
    """Equations of motion; units: separation = 1, angular velocity = 1."""
    x, y, u, v = s
    r1, r2 = hypot(x + mu, y) ** 3, hypot(x - 1 + mu, y) ** 3
    return (u, v, 2 * v + x - (1 - mu) * (x + mu) / r1 - mu * (x - 1 + mu) / r2,
            -2 * u + y - (1 - mu) * y / r1 - mu * y / r2)


def run(s, mu, t_end, n):
    """Fourth-order Runge-Kutta; yields (time, state)."""
    h = t_end / n
    for i in range(n + 1):
        yield i * h, s
        k1 = deriv(s, mu)
        k2 = deriv([a + h / 2 * k for a, k in zip(s, k1)], mu)
        k3 = deriv([a + h / 2 * k for a, k in zip(s, k2)], mu)
        k4 = deriv([a + h * k for a, k in zip(s, k3)], mu)
        s = [a + h / 6 * (p + 2 * q + 2 * r + w) for a, p, q, r, w in zip(s, k1, k2, k3, k4)]


def l1(mu):
    """Position of L1 on the axis, by bisection."""
    lo, hi = 0.0, 1 - mu - 1e-6
    for _ in range(80):
        m = (lo + hi) / 2
        if m - (1 - mu) / (m + mu) ** 2 + mu / (m - 1 + mu) ** 2 < 0:
            lo = m
        else:
            hi = m
    return lo


JUP = 1 / 1048.35                 # mass fraction of Jupiter
# --- Left: rotating frame ---
Cx, Cy, S = 165, 160, 112


def q(x, y):
    return Cx + S * x, Cy - S * y


path(f"M{Cx - S} {Cy}a{S} {S} 0 1 0 {2 * S} 0a{S} {S} 0 1 0 {-2 * S} 0", INK, 0.9, "2 4")
start = (cos(radians(75)) - JUP, sin(radians(75)), 0, 0)
turns = 13
track = [q(s[0], s[1]) for i, (t, s) in enumerate(run(start, JUP, 2 * pi * turns, 13000)) if i % 80 == 0]
path(poly(track), BLUE, 1.2)
dot(*q(0, 0), 9, OCHRE)
dot(*q(1, 0), 6, INK)
hill = (JUP / 3) ** (1 / 3)
L4 = (0.5 - JUP, sqrt(3) / 2)
path(poly([q(0, 0), q(*L4), q(1, 0)], True), INK, 0.8, "5 3")
for name, pos, dx, dy in (("1", (l1(JUP), 0), -8, -9), ("2", (1 + hill, 0), 6, -9), ("3", (-1, 0), 8, -8),
                          ("4", L4, 8, -4), ("5", (L4[0], -L4[1]), 9, 14)):
    x, y = q(*pos)
    path(f"M{x - 4:.1f} {y - 4:.1f}l8 8m0 -8l-8 8", RED, 2)
    text(x + dx, y + dy, it("L", name), RED, "end" if name == "1" else "start")
text(*[Cx, Cy + 25], "Sun", INK, "middle")
text(Cx + S + 6, Cy + 22, "Jupiter", INK, "middle")
text(12, 20, "frame turning with Jupiter")
text(12, 302, f"solid curve: 13 turns, about 154 years", BLUE)


# --- Right: growth of a small displacement ---
def px(t):
    return 405 + t / 5 * 240


def py(d):
    return 250 - (log10(d) + 5) / 5 * 210


def curve(mu, point, along, t_end, cut, color, dash):
    """Distance against time after release at rest, 0.001 away in the direction along."""
    pts = []
    n = int(800 * t_end)
    step = 4 if t_end == 1 else 24
    for i, (t, s) in enumerate(run((point[0] + 0.001 * along[0], point[1] + 0.001 * along[1], 0, 0), mu, 2 * pi * t_end, n)):
        d = hypot(s[0] - point[0], s[1] - point[1])
        if d > cut:
            break
        if i % step == 0:
            pts.append((px(t / (2 * pi)), py(d)))
    path(poly(pts), color, 1.9, dash)
    return pts


path("M405 40V250H645")
path("".join(f"M405 {py(10.0 ** -n):.1f}h-4" for n in range(6)) + "".join(f"M{px(t):.1f} 250v4" for t in range(6)))
for n, lab in enumerate(["1", "0.1", "0.01", "0.001", "10⁻⁴", "10⁻⁵"]):
    text(397, py(10.0 ** -n) + 4, lab, INK, "end")
for t in range(6):
    text(px(t), 268, str(t), INK, "middle")
TANGENT = (-sqrt(3) / 2, 0.5)      # along the orbit, at L4
curve(JUP, (l1(JUP), 0), (1, 0), 1, 0.05, RED, "2 3")
curve(1 / 11, (0.5 - 1 / 11, sqrt(3) / 2), TANGENT, 5, 0.3, OCHRE, "7 4")
curve(JUP, L4, TANGENT, 5, 0.3, BLUE, "")
text(425, 90, it("L", "1"), RED)
text(px(5.1), 120, f"{it('L')}₄, mass ratio 10", OCHRE, "end")
text(px(5), 156, f"{it('L')}₄, Sun and Jupiter", BLUE, "end")
text(525, 290, "time (turns of the frame)", INK, "middle")
text(350, 20, "distance from the point / separation")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
