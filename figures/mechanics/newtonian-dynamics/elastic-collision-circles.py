"""Final velocity of the projectile in a two-dimensional elastic collision, target at rest.

Its tip lies on a circle centred on the centre-of-mass velocity. Left: equal masses, the circle
passes through the origin and the two final velocities are perpendicular. Right: a projectile twice
as heavy as the target cannot be deflected by more than 30 degrees.
Used by content/mechanics/newtonian-dynamics/elastic-collisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/elastic-collision-circles.py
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
S = 220                                     # pixels for the initial speed v1


def panel(x0, y0, ratio, theta_cm):
    """Draw for m1/m2 = ratio and a deflection theta_cm in the centre-of-mass frame."""
    vcm, u1 = ratio / (1 + ratio), 1 / (1 + ratio)      # V and the radius, in units of v1
    v1 = vcm + u1 * cos(theta_cm), u1 * sin(theta_cm)
    v2 = ratio * (1 - v1[0]), -ratio * v1[1]            # from momentum conservation
    assert abs(ratio * hypot(*v1) ** 2 + hypot(*v2) ** 2 - ratio) < 1e-9     # energy
    q = lambda v: (x0 + S * v[0], y0 - S * v[1])        # noqa: E731
    out.append(f'<circle cx="{x0 + S * vcm:.1f}" cy="{y0}" r="{S * u1:.1f}" stroke="{OCHRE}" '
               f'stroke-width="1.5" stroke-dasharray="5 3"/>')
    out.append(arrow(x0, y0, x0 + S, y0, INK, 1.8))
    return q, v1, v2, vcm, u1


v1i = it("v") + sub(1)
v1p, v2p = it("v") + sub(1) + up("′"), it("v") + sub(2) + up("′")

# Left: equal masses, deflection 30 degrees in the laboratory.
X0, Y0 = 48, 155
q, v1, v2, vcm, u1 = panel(X0, Y0, 1.0, pi / 3)
out.append(text(158, 18, "Equal masses", anchor="middle"))
x1, y1 = q(v1)
out.append(arrow(X0, Y0, x1, y1, BLUE, 2.6))
out.append(arrow(X0, Y0, *q(v2), RED, 2.6, "7 3"))
out.append(arrow(x1, y1, X0 + S, Y0, RED, 1.3, "2 3"))
assert abs(v1[0] * v2[0] + v1[1] * v2[1]) < 1e-9
a, b = atan2(v1[1], v1[0]), atan2(v2[1], v2[0])
r = 15
pts = [(X0 + r * cos(a), Y0 - r * sin(a)), (X0 + r * (cos(a) + cos(b)), Y0 - r * (sin(a) + sin(b))),
       (X0 + r * cos(b), Y0 - r * sin(b))]
out.append("<path d=\"M" + "L".join("%.1f %.1f" % p for p in pts) + f'" stroke="{INK}"/>')
out.append(f'<circle cx="{X0 + S * vcm:.1f}" cy="{Y0}" r="3.5" fill="{OCHRE}"/>')
out.append(text(X0 + S * vcm, Y0 + 18, it("V"), OCHRE, "middle"))
out.append(text(X0 + S + 6, Y0 + 4, v1i))
out.append(text(X0 + 82, 92, v1p, BLUE))
out.append(text(*[c + d for c, d in zip(q(v2), (-12, 18))], v2p, RED))
out.append(text(x1 - 4, y1 + 40, v2p, RED))
out.append(text(158, 290, v1p + " and " + v2p + " are perpendicular", anchor="middle"))

# Right: m1 = 2 m2 at the largest deflection, where the line from the origin touches the circle.
X0 = 392
ratio = 2.0
theta = pi / 2 + atan2(1 / ratio, sqrt(1 - 1 / ratio ** 2))     # centre-of-mass angle at the maximum
q, v1, v2, vcm, u1 = panel(X0, Y0, ratio, theta)
out.append(text(512, 18, "Projectile twice as heavy as the target", anchor="middle"))
tmax = atan2(v1[1], v1[0])
assert abs(sin(tmax) - 1 / ratio) < 1e-9
k = 1.42
out.append(f'<path d="M{X0} {Y0}L{X0 + S * k * v1[0]:.1f} {Y0 - S * k * v1[1]:.1f}M{X0} {Y0}'
           f'L{X0 + S * k * v1[0]:.1f} {Y0 + S * k * v1[1]:.1f}" stroke="{INK}" stroke-dasharray="2 4"/>')
x1, y1 = q(v1)
xc = X0 + S * vcm
out.append(f'<path d="M{xc:.1f} {Y0}L{x1:.1f} {y1:.1f}" stroke="{OCHRE}" stroke-width="1.5"/>')
out.append(arrow(X0, Y0, x1, y1, BLUE, 2.6))
out.append(f'<circle cx="{xc:.1f}" cy="{Y0}" r="3.5" fill="{OCHRE}"/>')
out.append(f'<path d="M{X0 + 34} {Y0}A34 34 0 0 0 {X0 + 34 * cos(tmax):.1f} {Y0 - 34 * sin(tmax):.1f}" stroke="{INK}"/>')
out.append(text(X0 + 38, Y0 - 5, "30°"))
out.append(text(xc, Y0 + 18, it("V"), OCHRE, "middle"))
out.append(text(X0 + S + 6, Y0 + 4, v1i))
out.append(text(X0 + 48, 100, v1p, BLUE))
out.append(text((xc + x1) / 2 + 8, (Y0 + y1) / 2 + 2, "radius", OCHRE))
out.append(text(512, 290, "no deflection beyond 30°", anchor="middle"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
