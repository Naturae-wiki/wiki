"""How the 3:2 mean-motion resonance keeps Pluto away from Neptune.

Left: a Keplerian orbit with three halves of Neptune's period and Pluto's eccentricity, drawn in the
frame that turns with Neptune. It closes after two revolutions, with perihelia 90 degrees from Neptune.
Right: planar numerical integration (Runge-Kutta 4) of a massless body under the Sun and a Neptune on
a circular orbit: the resonant angle 3 l - 2 l_N - w for a start at the resonant semi-major axis
(it librates) and for a start 1.2 per cent farther out (it circulates, and the orbit is scattered).
Used by content/astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/planetary-systems-and-exoplanets/pluto-neptune-resonance.py
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 680, 330
A_N, P_N, MU = 30.07, 164.8, 1 / 19412  # Neptune: au, years, mass in solar masses
A_RES, ECC = 1.5 ** (2 / 3), 0.25       # semi-major axis in units of Neptune's


def kepler(m, e):
    """Eccentric anomaly by Newton's method."""
    x = m
    for _ in range(20):
        x -= (x - e * sin(x) - m) / (1 - e * cos(x))
    return x


def rotating_path():
    """Points (au) over three periods of Neptune, with Neptune fixed on the positive x axis."""
    pts = []
    for i in range(181):
        t = 6 * pi * i / 180
        x = kepler(t / 1.5, ECC)
        r = A_RES * (1 - ECC * cos(x))
        nu = 2 * atan2(sqrt(1 + ECC) * sin(x / 2), sqrt(1 - ECC) * cos(x / 2))
        ang = nu - t + pi / 2           # perihelion 90 degrees ahead of Neptune at t = 0
        pts.append((A_N * r * cos(ang), A_N * r * sin(ang)))
    return pts


def integrate(a, lag, years, steps=100):
    """Resonant angle (degrees) once per Neptune period; also the smallest distance to Neptune (au)."""
    l0 = -pi / 2 + lag

    def acc(t, x, y):
        xn, yn = cos(t + l0), sin(t + l0)
        dx, dy, r3 = xn - x, yn - y, hypot(x, y) ** 3
        d3 = hypot(dx, dy) ** 3
        return -x / r3 + MU * (dx / d3 - xn), -y / r3 + MU * (dy / d3 - yn)

    def f(t, s):
        ax, ay = acc(t, s[0], s[1])
        return s[2], s[3], ax, ay

    s = (a * (1 - ECC), 0.0, 0.0, sqrt((1 + ECC) / (a * (1 - ECC))))
    h, t, out_, dmin = 2 * pi / steps, 0.0, [], 9.0
    for n in range(int(years / P_N * steps)):
        if n % steps == 0:
            x, y, vx, vy = s
            r, am = hypot(x, y), x * vy - y * vx
            ex, ey = vy * am - x / r, -vx * am - y / r
            e, w = hypot(ex, ey), atan2(ey, ex)
            nu = atan2(y, x) - w
            ea = 2 * atan2(sqrt(1 - e) * sin(nu / 2), sqrt(1 + e) * cos(nu / 2))
            lam = ea - e * sin(ea) + w
            out_.append((t / (2 * pi) * P_N, degrees(3 * lam - 2 * (t + l0) - w) % 360))
        dmin = min(dmin, hypot(s[0] - cos(t + l0), s[1] - sin(t + l0)))
        k1 = f(t, s)
        k2 = f(t + h / 2, [u + h / 2 * v for u, v in zip(s, k1)])
        k3 = f(t + h / 2, [u + h / 2 * v for u, v in zip(s, k2)])
        k4 = f(t + h, [u + h * v for u, v in zip(s, k3)])
        s = tuple(u + h / 6 * (p + 2 * q + 2 * r_ + z) for u, p, q, r_, z in zip(s, k1, k2, k3, k4))
        t += h
    return out_, dmin * A_N


def text(x, y, s, anchor="start", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# Left: rotating frame
CX, CY, SC = 150, 172, 2.55
text(8, 18, "(a) frame turning with Neptune")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{A_N * SC:.1f}" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
path = " ".join(f"{CX + x * SC:.1f},{CY - y * SC:.1f}" for x, y in rotating_path())
out.append(f'<polyline points="{path}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="6" fill="{OCHRE}"/>')
out.append(f'<circle cx="{CX + A_N * SC:.1f}" cy="{CY}" r="6" fill="{RED}"/>')
text(CX, CY + 22, "Sun", "middle")
text(CX + A_N * SC - 10, CY - 10, "Neptune", "end", RED)
text(CX, 320, "Pluto’s path (solid) over 494 years", "middle", BLUE)

# Right: resonant angle
L, R, T, B, YEARS = 372, 668, 44, 270, 60000
px = lambda t: L + t / YEARS * (R - L)
py = lambda d: B - d / 360 * (B - T)
text(330, 18, "(b) resonant angle φ, degrees")
ticks = "".join(f"M{px(k * 1e4):.0f} {B}v4" for k in range(7)) + "".join(f"M{L} {py(d):.1f}h-4" for d in (0, 90, 180, 270, 360))
out.append(f'<path d="M{L} {T}V{B}H{R}{ticks}" fill="none" stroke="{INK}"/>')
for k in range(0, 7, 2):
    text(px(k * 1e4), B + 18, k * 10, "middle")
for d in (0, 90, 180, 270, 360):
    text(L - 7, py(d) + 5, d, "end")
text((L + R) / 2, B + 37, "time, thousands of years", "middle")
inside, d_in = integrate(A_RES, radians(41), YEARS)
outside, d_out = integrate(A_RES * 1.012, radians(20), YEARS)
print(f"smallest distance to Neptune: librating {d_in:.1f} au, circulating {d_out:.1f} au")
print("librating range", min(p for _, p in inside), max(p for _, p in inside))
dots = "".join(f"M{px(t):.0f} {py(p):.0f}h0" for t, p in outside)
out.append(f'<path d="{dots}" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
line = " ".join(f"{px(t):.1f},{py(p):.1f}" for t, p in inside[::4])
out.append(f'<polyline points="{line}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
text(L + 2, 38, "line: librates", color=BLUE)
text(R, 38, "dots: circulates", "end", RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
