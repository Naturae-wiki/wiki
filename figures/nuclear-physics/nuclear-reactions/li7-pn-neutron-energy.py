"""Kinematics near threshold of 7Li(p,n)7Be, non-relativistic.

Left: velocities in the laboratory as the sum of the centre-of-mass velocity V and the neutron
velocity u in the centre-of-mass frame, for a proton energy of 1.90 MeV, where u < V: the neutron
goes forward inside a cone and each angle has two speeds.
Right: neutron laboratory energy against proton energy at three laboratory angles.
Used by content/nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics.md.

Run: python figures/nuclear-physics/nuclear-reactions/li7-pn-neutron-energy.py
"""
from math import asin, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330
Y0, Y1 = 270, 30
MA, MB, MC, MD = 1.007825, 7.016003, 1.008665, 7.016929  # p, 7Li, n, 7Be (atomic masses, u)
Q = -1.6442                                              # MeV


def root_terms(t, th):
    """sqrt(T_n) = a +- sqrt(d); returns a and d."""
    a = sqrt(MA * MC * t) * cos(th) / (MC + MD)
    return a, a * a + (MD * Q + (MD - MA) * t) / (MC + MD)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- left: velocity diagram at 1.90 MeV; speeds in units of sqrt(2 MeV/u)
T = 1.90
V = sqrt(MA * T) / (MC + MD)
u = sqrt(MD * (Q + T * (MC + MD - MA) / (MC + MD)) / (MC * (MC + MD)))
S = 150 / V
ox, oy = 28, 158
cx, r = ox + S * V, S * u
thm = asin(u / V)
th = 0.62 * thm
p, q = cos(th), sin(th)
root = sqrt(u * u - (V * q) ** 2)
far, near = S * (V * p + root), S * (V * p - root)


def arrow(xa, ya, xb, yb, color, dash="", w=2):
    L = sqrt((xb - xa) ** 2 + (yb - ya) ** 2)
    ex, ey = (xb - xa) / L, (yb - ya) / L
    hx, hy = xb - 8 * ex, yb - 8 * ey
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{xa:.1f} {ya:.1f}L{hx:.1f} {hy:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'
            f'<path d="M{hx - 3 * ey:.1f} {hy + 3 * ex:.1f}L{xb:.1f} {yb:.1f}L{hx + 3 * ey:.1f} {hy - 3 * ex:.1f}z" '
            f'fill="{color}" stroke="none"/>')


out.append(f'<g fill="none"><circle cx="{cx:.1f}" cy="{oy}" r="{r:.1f}" stroke="{INK}" stroke-dasharray="3 3"/>')
tl = S * sqrt(V * V - u * u) * 1.18
for s in (1, -1):
    out.append(f'<path d="M{ox} {oy}l{tl * cos(thm):.1f} {-s * tl * sin(thm):.1f}" stroke="{INK}" stroke-width=".8"/>')
out.append(arrow(ox, oy, cx, oy, INK))
out.append(arrow(ox, oy, ox + far * p, oy - far * q, BLUE))
out.append(arrow(ox, oy, ox + near * p, oy - near * q, RED, "5 3"))
out.append(arrow(cx, oy, ox + far * p, oy - far * q, GREEN, "2 3"))
out.append("</g>")
out.append(f'<text x="{cx - 26:.1f}" y="{oy + 18}">V</text>')
out.append(f'<text x="{(cx + ox + far * p) / 2 + 9:.1f}" y="{oy - far * q / 2 + 12:.1f}" fill="{GREEN}">u</text>')
out.append(f'<text x="{ox + far * p + 6:.1f}" y="{oy - far * q - 4:.1f}" fill="{BLUE}">fast</text>')
out.append(f'<text x="{ox + near * p + 6:.1f}" y="{oy - near * q + 14:.1f}" fill="{RED}">slow</text>')
out.append(f'<text x="160" y="16" text-anchor="middle" font-weight="bold">velocities at 1.90 MeV (u &lt; V)</text>')
out.append(f'<text x="160" y="288" text-anchor="middle">one direction, two neutron speeds;</text>')
out.append(f'<text x="160" y="305" text-anchor="middle">thin lines: largest angle, {thm * 180 / pi:.0f}°</text>')

# --- right: neutron energy against proton energy
A0, A1, E1 = 1.86, 2.10, 0.40


def x(t): return 400 + (t - A0) / (A1 - A0) * 285
def y(e): return Y0 - e / E1 * (Y0 - Y1)


tk = "".join(f"M{x(1.90 + .05 * k):.1f} {Y0}v4" for k in range(5))
tk += "".join(f"M400 {y(.1 * k):.1f}h-4" for k in range(5))
out.append(f'<path d="M400 {Y1 - 6}V{Y0}H688{tk}" fill="none" stroke="{INK}"/>')
for deg, color, dash in ((0, BLUE, ""), (30, RED, "7 4"), (90, GREEN, "2 3")):
    ang = deg * pi / 180
    lo = 1.8
    hi = 2.0
    for _ in range(60):                 # first proton energy with a real solution
        mid = (lo + hi) / 2
        a, d = root_terms(mid, ang)
        lo, hi = (lo, mid) if d >= 0 else (mid, hi)
    ts = [hi + (A1 - hi) * (k / 40) ** 2 for k in range(41)]
    up, dn = [], []
    for t in ts:
        a, d = root_terms(t, ang)
        d = sqrt(max(d, 0))
        up.append((t, (a + d) ** 2))
        if a - d > 0 and a > 1e-9:
            dn.append((t, (a - d) ** 2))
    pts = dn[::-1] + up
    s = " ".join(f"{x(t):.1f},{y(e):.1f}" for t, e in pts if e <= E1)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
for k in range(5):
    out.append(f'<text x="{x(1.90 + .05 * k):.1f}" y="{Y0 + 17}" text-anchor="middle">{1.90 + .05 * k:.2f}</text>')
    out.append(f'<text x="393" y="{y(.1 * k) + 4:.1f}" text-anchor="end">{.1 * k:.1f}</text>')
out.append(f'<text x="543" y="{Y0 + 38}" text-anchor="middle">proton energy (MeV)</text>')
out.append(f'<text transform="translate(362 150) rotate(-90)" text-anchor="middle">neutron energy (MeV)</text>')
out.append(f'<text x="543" y="16" text-anchor="middle" font-weight="bold">⁷Li(p,n)⁷Be: neutron energy</text>')
out.append(f'<text x="596" y="92" fill="{BLUE}">0°</text><text x="640" y="136" fill="{RED}">30°</text>')
out.append(f'<text x="640" y="228" fill="{GREEN}">90°</text>')
out.append(f'<path d="M{x(1.8804):.1f} 160V{y(0.0297) - 5:.1f}" stroke="{INK}" stroke-width=".8"/>')
out.append(f'<text x="{x(1.8804) - 18:.1f}" y="152">threshold 1.880</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
