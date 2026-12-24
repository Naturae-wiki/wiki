"""Poinsot's construction for a torque-free rigid body.

Left: section of the inertia ellipsoid of a symmetric body (I1 = I2 = 1, I3 = 2.2) through its
axis, touching the invariable plane at the tip of omega; L points down here. Right: path of the
contact point on the plane (herpolhode) for a body with I = 1, 2, 3, from Euler's equations.
Used by content/mechanics/rigid-body/torque-free-rigid-body.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/poinsot-construction.py
"""
from math import atan2, cos, hypot, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(s, sub=""):
    """Italic symbol with an optional subscript."""
    tail = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, w=1.5, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{extra}/>')


def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, w, dash)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')


# --- Left: ellipsoid on the plane; body axis at angle TILT from L ---
IA, IC, TILT = 1.0, 2.2, radians(40)
# Body axes in the section: e3 along the symmetry axis, e1 across it. Page: x right, y down = L.
e3, e1 = (sin(TILT), cos(TILT)), (cos(TILT), -sin(TILT))
L1, L3 = e1[1], e3[1]                       # components of the unit vector L on e1 and e3
w1, w3 = L1 / IA, L3 / IC                    # omega = L / I, component by component
two_k = w1 * L1 + w3 * L3
S = 150
CX, CY = 170, 128


def page(a, c):
    """Body components (a along e1, c along e3) -> pixels."""
    return CX + S * (a * e1[0] + c * e3[0]), CY + S * (a * e1[1] + c * e3[1])


ra, rc = sqrt(two_k / IA), sqrt(two_k / IC)  # semi-axes of I1 a^2 + I3 c^2 = 2K
pts = [page(ra * cos(radians(k)), rc * sin(radians(k))) for k in range(0, 360, 6)]
path(poly(pts) + "z", INK, 1.8, "", OCHRE, ' fill-opacity="0.18"')
plane = CY + S * two_k                       # distance 2K / L, with L = 1
path(f"M20 {plane:.1f}H320", INK, 2.5)
text(24, plane + 17, "invariable plane")
tipx, tipy = page(w1, w3)
a0, a1 = page(0, -rc * 1.35), page(0, rc * 1.3)
path(f"M{a0[0]:.1f} {a0[1]:.1f}L{a1[0]:.1f} {a1[1]:.1f}", GREEN, 1.6, "8 3 2 3")
text(a0[0] - 6, a0[1] + 4, "body axis", "end", GREEN)
arrow(CX, CY, tipx, tipy, BLUE, 2.8)
arrow(CX, CY, CX, CY + S * 0.98, RED, 2.8)
text(CX + 9, CY + S * 0.98, it("L"), "start", RED, ' font-size="14"')
text((CX + tipx) / 2 + (8 if tipx > CX else -8), (CY + tipy) / 2, it("ω"),
     "start" if tipx > CX else "end", BLUE, ' font-size="14"')
out.append(f'<circle cx="{tipx:.1f}" cy="{tipy:.1f}" r="4.5" fill="{INK}"/>')
text(24, plane + 34, "contact point, at rest")
xd = 300
path(f"M{CX} {CY}H{xd + 6}", INK, 0.8, "2 3")
path(f"M{xd} {CY + 2}V{plane - 2:.1f}M{xd - 3} {CY + 9}l3 -7l3 7M{xd - 3} {plane - 9:.1f}l3 7l3 -7", INK, 1)
text(xd - 6, (CY + plane) / 2 + 4, f"2{it('K')} / {it('L')}", "end")
text(170, 306, "seen from the side", "middle")

# --- Right: herpolhode of an asymmetric body, seen along L ---
J = (1.0, 2.0, 3.0)
start = (0.55, 0.0, 0.62)                    # initial omega in the body frame


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def deriv(s):
    """State: omega in the body frame, then two space-fixed unit vectors u, v in body components."""
    w, u, v = s[:3], s[3:6], s[6:]
    jw = tuple(j * x for j, x in zip(J, w))
    return tuple(x / j for x, j in zip(cross(jw, w), J)) + cross(u, w) + cross(v, w)


lvec = tuple(j * x for j, x in zip(J, start))
lmag = sqrt(dot(lvec, lvec))
n = tuple(x / lmag for x in lvec)
u0 = (0.0, 1.0, 0.0)                         # perpendicular to L, because L2 = 0 at the start
state = start + u0 + cross(n, u0)
track, h = [], 0.01
for k in range(2401):
    if k % 10 == 0:
        track.append((dot(state[:3], state[3:6]), dot(state[:3], state[6:])))
    k1 = deriv(state)
    k2 = deriv([a + h / 2 * b for a, b in zip(state, k1)])
    k3 = deriv([a + h / 2 * b for a, b in zip(state, k2)])
    k4 = deriv([a + h * b for a, b in zip(state, k3)])
    state = tuple(a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(state, k1, k2, k3, k4))
radii = [hypot(*p) for p in track]
QX, QY = 500, 150
SC = 125 / max(radii)
for r in (min(radii), max(radii)):
    out.append(f'<circle cx="{QX}" cy="{QY}" r="{r * SC:.1f}" fill="none" stroke="{INK}" stroke-dasharray="5 4"/>')
path(poly((QX + SC * x, QY - SC * y) for x, y in track), BLUE, 1.8)
out.append(f'<circle cx="{QX}" cy="{QY}" r="4" fill="{RED}"/>')
text(QX + 8, QY + 4, it("L"), "start", RED, ' font-size="14"')
text(QX, 306, "path of the contact point on the plane", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
