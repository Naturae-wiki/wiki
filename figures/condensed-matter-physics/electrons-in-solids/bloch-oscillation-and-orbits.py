"""Semiclassical motion of a band electron: Bloch oscillation and orbits in a magnetic field.

Left: electron starting at rest at the bottom of E = -(W/2) cos ka in a constant electric field: displacement
along the force, (1 - cos wt)/2 in units of W/(e field), and velocity, sin wt in units of its maximum.
Right: contours of E = -(W/4)(cos kx a + cos ky a); in a magnetic field along +z the electron moves along
them, with dk/dt = -(e/hbar) v x B.
Used by content/condensed-matter-physics/electrons-in-solids/semiclassical-electron-dynamics.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/bloch-oscillation-and-orbits.py
"""
from math import acos, cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 720, 330
X0, X1, Y0, Y1 = 58, 330, 262, 50      # left plot
KX, KY, KS = 480, 200, 82              # pixel of Gamma and pixels per pi/a on the right


def px(s):
    return X0 + s / 3 * (X1 - X0)


def py(v):
    return Y0 - (v + 1.1) / 2.2 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, extra, close=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}{close}" fill="none" {extra}/>'


def orbit(c, n=16):
    """Contour cos x + cos y = c > 0 around the origin, in units of pi/a, anticlockwise."""
    top = acos(c - 1)
    # parametrise the first quadrant by angle, solving for the radius by bisection
    pts = []
    for i in range(4 * n):
        a = 2 * pi * i / (4 * n)
        lo, hi = 0.0, 1.5 * top
        for _ in range(40):
            r = (lo + hi) / 2
            lo, hi = (r, hi) if cos(r * cos(a)) + cos(r * sin(a)) > c else (lo, r)
        pts.append((lo * cos(a) / pi, lo * sin(a) / pi))
    return pts


def velocity(x, y):
    return sin(pi * x), sin(pi * y)


def arrow(x, y, dx, dy, color, s=6):
    """Arrowhead at pixel (x, y) along pixel direction (dx, dy)."""
    n = hypot(dx, dy)
    dx, dy = dx / n, dy / n
    p = [(x + s * dx, y + s * dy), (x - s * dx - s * .8 * dy, y - s * dy + s * .8 * dx),
         (x - s * dx + s * .8 * dy, y - s * dy - s * .8 * dx)]
    return f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in p)}Z" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
ticks = "".join(f"M{px(s):.1f} {Y0}v4" for s in range(4)) + "".join(f"M{X0} {py(v):.1f}h-4" for v in (-1, 0, 1))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 3"/>')
S = [i / 40 for i in range(121)]
out.append(line([(px(s), py((1 - cos(2 * pi * s)) / 2)) for s in S], f'stroke="{BLUE}" stroke-width="2.2"'))
out.append(line([(px(s), py(sin(2 * pi * s))) for s in S], f'stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"'))
out += [text(px(s), Y0 + 17, str(s)) for s in range(4)]
out += [text(X0 - 8, py(v) + 4, str(v).replace("-", "−"), anchor="end") for v in (-1, 0, 1)]
out.append(text((X0 + X1) / 2, Y0 + 38, "time / Bloch period"))
out.append(text((X0 + X1) / 2, 18, "constant electric field"))
out.append(f'<path d="M62 34h26" stroke="{BLUE}" stroke-width="2.2"/><path d="M196 34h26" stroke="{RED}" '
           'stroke-width="2" stroke-dasharray="6 4"/>')
out += [text(93, 38, "displacement", BLUE, "start"), text(227, 38, "velocity", RED, "start")]

# --- right: orbits around Gamma = (0, 0) and M = (1, 1)
def kp(x, y):
    return KX + x * KS, KY - y * KS


out.append(text(KX + KS / 2, 18, "magnetic field towards the reader"))
gx, gy = kp(-1, 1)
out.append(f'<rect x="{gx}" y="{gy}" width="{2 * KS}" height="{2 * KS}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>')
half = [kp(1, 0), kp(0, 1), kp(-1, 0), kp(0, -1)]
out.append(line(half, f'stroke="{INK}" stroke-width="1.2" stroke-dasharray="1.5 3"', "Z"))
for (cx, cy), color, dash, sign in (((0, 0), BLUE, "", 1), ((1, 1), RED, ' stroke-dasharray="7 3"', -1)):
    pts = orbit(1.0)
    out.append(line([kp(cx + x, cy + y) for x, y in pts], f'stroke="{color}" stroke-width="2.2"{dash}', "Z"))
    for i in (8, 24, 40, 56):
        x, y = cx + pts[i][0], cy + pts[i][1]
        vx, vy = velocity(x, y)
        dkx, dky = -vy, vx                 # -(v x z) = (-vy, vx)
        X, Y = kp(x, y)
        out.append(arrow(X, Y, dkx, -dky, color))
        if i == 24 or (sign < 0 and i == 40) or (sign > 0 and i == 56):   # velocity arrow
            n = hypot(vx, vy)
            ex, ey = X + 30 * vx / n, Y - 30 * vy / n
            out.append(f'<path d="M{X:.1f} {Y:.1f}L{ex:.1f} {ey:.1f}" stroke="{INK}" stroke-width="1.3"/>')
            out.append(arrow(ex, ey, vx, -vy, INK, 4))
for (x, y), s in (((0, 0), "Γ"), ((1, 1), "M")):
    X, Y = kp(x, y)
    out += [f'<circle cx="{X}" cy="{Y}" r="2.5"/>', text(X + 10, Y - 5, s)]
out += [text(628, 212, "around filled states:", BLUE), text(628, 228, "anticlockwise", BLUE),
        text(672, 66, "around", RED), text(672, 82, "empty states:", RED), text(672, 98, "clockwise", RED),
        text(KX + KS / 2, Y0 + 45, "wave-vector plane; thin arrows: velocity"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
