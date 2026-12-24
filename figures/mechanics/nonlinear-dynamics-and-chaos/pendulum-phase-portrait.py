"""Phase portraits of a pendulum without and with damping, and a patch of states carried by the flow.

State: angle theta and angular velocity in units of omega0; time in units of 1/omega0.
Used by content/mechanics/nonlinear-dynamics-and-chaos/phase-space.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/pendulum-phase-portrait.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


def rk4(f, s, h):
    """One fourth-order Runge-Kutta step."""
    a = f(s)
    b = f([x + h / 2 * k for x, k in zip(s, a)])
    c = f([x + h / 2 * k for x, k in zip(s, b)])
    d = f([x + h * k for x, k in zip(s, c)])
    return [x + h / 6 * (p + 2 * q + 2 * r + t) for x, p, q, r, t in zip(s, a, b, c, d)]


G = 0.35                 # damping of the right-hand pendulum, in units of omega0
Y0, SX, SY = 178, 39, 46
CX = (184, 508)          # pixel column of theta = 0 in each panel
TM = 3.6                 # largest angle shown


def to(p, x, y):
    return CX[p] + SX * x, Y0 - SY * y


def flow(g):
    return lambda s: [s[1], -sin(s[0]) - g * s[1]]


def area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


for p, name in enumerate(("no damping", f"with damping, {it('γ')} = {G} {it('ω')}₀")):
    x0, x1 = CX[p] - SX * TM, CX[p] + SX * TM
    out.append(f'<path d="M{x0:.1f} 40V316H{x1:.1f}V40z" fill="none" stroke="{INK}"/>')
    text(CX[p], 28, name, "middle")
    for v, s in ((-pi, "−π"), (0, "0"), (pi, "π")):
        text(CX[p] + SX * v, 333, s, "middle")
        out.append(f'<path d="M{CX[p] + SX * v:.1f} 316v4" stroke="{INK}"/>')
    for v in range(-3, 4):
        out.append(f'<path d="M{x0:.1f} {Y0 - SY * v}h-4" stroke="{INK}"/>')
        if p == 0:
            text(x0 - 8, Y0 - SY * v + 4, str(v).replace("-", "−"), "end")
    text(CX[p], 353, f"angle {it('θ')} (rad)", "middle")
out.append(f'<text transform="translate(16 {Y0}) rotate(-90)" text-anchor="middle">'
           f"{it('θ')}′ / {it('ω')}₀</text>")

# Left: level curves of the energy e = v^2/2 - cos(theta).
for amp in (0.6, 1.25, 1.9, 2.5):
    top = [(amp * sin(k * pi / 32), 0) for k in range(-16, 17)]
    top = [(a, sqrt(max(0, 2 * (cos(a) - cos(amp))))) for a, _ in top]
    line([to(0, *q) for q in top + [(a, -v) for a, v in reversed(top)]], BLUE, 1.4)
    head(*to(0, 0, 2 * sin(amp / 2)), 1, 0, BLUE)
for sg in (1, -1):
    xs = [-TM + k * TM / 14 for k in range(29)]
    line([to(0, a, sg * 2 * abs(cos(a / 2))) for a in xs], RED, 2, "7 4")
    line([to(0, a, sg * sqrt(2 * (1.9 + cos(a)))) for a in xs], GREEN, 1.4, "2 3")
    head(*to(0, 0, sg * sqrt(5.8)), sg, 0, GREEN)
    head(*to(0, 1.5, sg * 2 * cos(.75)), sg, sg * .6, RED)

# Right: damped trajectories.
for start, stop in (((-3.6, 2.75), 11), ((3.6, -2.75), 11), ((-3.6, .9), 10), ((3.6, -.9), 10)):
    s, pts = list(start), [start]
    for k in range(int(stop / .02)):
        s = rk4(flow(G), s, .02)
        if abs(s[0]) > TM:
            break
        if k % 11 == 10:
            pts.append(tuple(s))
    line([to(1, *q) for q in pts], BLUE, 1.4)
    a, b = to(1, *pts[5]), to(1, *pts[6])
    head(*b, b[0] - a[0], b[1] - a[1], BLUE)

# The same patch of initial states in both panels, now and later.
for p, g in enumerate((0, G)):
    patch = [(-1.35 + .42 * cos(k * pi / 12), 1.0 + .42 * sin(k * pi / 12)) for k in range(24)]
    a0 = area(patch)
    later = []
    for s in patch:
        for _ in range(140):
            s = rk4(flow(g), s, .02)
        later.append(tuple(s))
    for q in (patch, later):
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (to(p, *z) for z in q))
        out.append(f'<polygon points="{pts}" fill="{OCHRE}" fill-opacity=".55" stroke="{INK}"/>')
    print("area ratio", area(later) / a0, exp(-g * 2.8))
    ax, ay = to(p, -1.35, 1.0)
    text(ax, ay + 4, "A", "middle", extra=' font-weight="bold"')
    ax, ay = to(p, sum(q[0] for q in later) / 24, sum(q[1] for q in later) / 24)
    text(ax, ay + 4, "B", "middle", extra=' font-weight="bold"')
    dot(*to(p, 0, 0))
    for sg in (1, -1):
        dot(*to(p, sg * pi, 0), RED, False)
save(660, 362)
