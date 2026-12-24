"""Computed signals of a planet in three detection methods.

Left: line-of-sight velocity of a star with a planet of 1 Jupiter mass at P = 4 d around a Sun-like star, for a
circular orbit and for eccentricity 0.5. Middle: brightness during a central transit of a Jupiter-size and of a
Neptune-size planet (uniform stellar disk). Right: microlensing by a star alone and with a planet (mass ratio 0.001,
projected distance 1.3 Einstein radii), from the images of the two-point lens, for a small source disk.
Used by content/astrophysics/planetary-systems-and-exoplanets/exoplanet-detection-methods.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/planetary-systems-and-exoplanets/planet-signals.py
"""
from math import acos, atan2, cos, pi, sin, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, TOP, BOT = 660, 300, 44, 236
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def panel(x0, w, xr, yr, xt, yt, title, xl, yl):
    """Draw a frame; return the function that turns data into pixels."""
    def p(x, y):
        return (x0 + (x - xr[0]) / (xr[1] - xr[0]) * w, BOT - (y - yr[0]) / (yr[1] - yr[0]) * (BOT - TOP))
    out.append(f'<path d="M{x0} {TOP}V{BOT}H{x0 + w}" fill="none" stroke="{INK}"/>')
    for t in xt:
        out.append(f'<path d="M{p(t, 0)[0]:.1f} {BOT}v5" stroke="{INK}"/>')
        text(p(t, 0)[0], BOT + 20, f"{t:g}".replace("-", "−"))
    for t in yt:
        y = p(xr[0], t)[1]
        out.append(f'<path d="M{x0} {y:.1f}h-5" stroke="{INK}"/>')
        text(x0 - 8, y + 5, f"{t:g}".replace("-", "−"), "end")
    text(x0 + w / 2, 22, title, extra=' font-weight="bold"')
    text(x0 + w / 2, BOT + 42, xl)
    text(x0, 38, yl, "middle", extra=' font-size="12"')
    return p


def curve(p, xs, ys, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join("{:.1f},{:.1f}".format(*p(x, y)) for x, y in zip(xs, ys))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{d}/>')


# --- Radial velocity ---
G, MSUN, MJ, DAY = 6.674e-11, 1.989e30, 1.898e27, 86400


def velocity(t, period, ecc, omega=0.6):
    """Velocity of the star (m/s) at time t, orbit seen edge on."""
    k = (2 * pi * G / (period * DAY)) ** (1 / 3) * MJ / (MSUN + MJ) ** (2 / 3) / sqrt(1 - ecc**2)
    m = 2 * pi * t / period
    e = m
    for _ in range(40):
        e -= (e - ecc * sin(e) - m) / (1 - ecc * cos(e))
    nu = 2 * atan2(sqrt(1 + ecc) * sin(e / 2), sqrt(1 - ecc) * cos(e / 2))
    return k * (cos(nu + omega) + ecc * cos(omega))


p = panel(46, 164, (0, 8), (-200, 220), (0, 2, 4, 6, 8), (-200, -100, 0, 100, 200), "radial velocity", "time (days)", "m/s")
ts = np.linspace(0, 8, 81)
curve(p, ts, [velocity(t, 4, 0) for t in ts], RED)
curve(p, ts, [velocity(t, 4, 0.5) for t in ts], BLUE, "5 3")
print("K circular", velocity(0, 4, 0) / cos(0.6))


# --- Transit ---
def blocked(d, k):
    """Fraction of a uniform disk of radius 1 hidden by a disk of radius k at distance d."""
    if d >= 1 + k:
        return 0
    if d <= 1 - k:
        return k * k
    a = acos((d * d + k * k - 1) / (2 * d * k))
    b = acos((d * d + 1 - k * k) / (2 * d))
    return (k * k * a + b - 0.5 * sqrt(4 * d * d - (1 + d * d - k * k) ** 2)) / pi


p = panel(276, 150, (-10, 10), (98.8, 100.2), (-10, 0, 10), (99, 99.5, 100), "transit", "time (hours)", "light (%)")
ts = np.linspace(-10, 10, 101)
HALF = 6.5          # hours for the planet's centre to cross one stellar radius (1 AU, Sun-like star)
curve(p, ts, [100 * (1 - blocked(abs(t) / HALF, 0.1005)) for t in ts], RED)
curve(p, ts, [100 * (1 - blocked(abs(t) / HALF, 0.0354)) for t in ts], BLUE, "5 3")
text(p(0, 99.06)[0], p(0, 99.06)[1], "Jupiter size", color=RED)
text(p(0, 99.70)[0], p(0, 99.70)[1], "Neptune size", color=BLUE)

# --- Microlensing ---
Q, S = 1e-3, 1.3
M1, M2 = 1 / (1 + Q), Q / (1 + Q)
Z1, Z2 = 0.0, S


def magnification(zeta):
    """Point-source magnification of the two-point lens (star at 0, planet at S), lengths in Einstein radii."""
    zeta = complex(zeta)
    zb = zeta.conjugate()
    z = np.poly1d([1, 0])
    prod = (z - Z1) * (z - Z2)
    lin = M1 * (z - Z2) + M2 * (z - Z1)
    a1, a2 = (zb - Z1) * prod + lin, (zb - Z2) * prod + lin
    total = 0
    for r in ((z - zeta) * a1 * a2 - M1 * prod * a2 - M2 * prod * a1).roots:
        rc = r.conjugate()
        if abs(r - M1 / (rc - Z1) - M2 / (rc - Z2) - zeta) < 1e-5:
            shear = M1 / (rc - Z1) ** 2 + M2 / (rc - Z2) ** 2
            total += 1 / abs(1 - abs(shear) ** 2)
    return total


SOURCE = [0.012 * sqrt((i + 0.5) / 60) * complex(cos(2.39996 * i), sin(2.39996 * i)) for i in range(60)]
XC, U0 = S - 1 / S, 0.25          # the planetary caustic lies near x = S - 1/S on the axis
ANGLE = np.arcsin(U0 / XC)
DIRECTION = complex(cos(ANGLE), -sin(ANGLE))
START = U0 * complex(sin(ANGLE), cos(ANGLE))
p = panel(486, 164, (-1.5, 1.5), (0.8, 4.6), (-1, 0, 1), (1, 2, 3, 4), "microlensing", "time / Einstein time", "brightening")
ts = np.concatenate([np.linspace(-1.5, 0.35, 45), np.linspace(0.37, 0.65, 40), np.linspace(0.67, 1.5, 20)])
us = [sqrt(U0**2 + t * t) for t in ts]
planet = [np.mean([magnification(START + t * DIRECTION + s) for s in SOURCE]) for t in ts]
curve(p, ts, planet, RED)
curve(p, ts[::3], [(u * u + 2) / (u * sqrt(u * u + 4)) for u in us[::3]], BLUE, "5 3")
print("caustic crossing near t =", sqrt(XC**2 - U0**2), "peak excess", max(a - (u * u + 2) / (u * sqrt(u * u + 4)) for a, u in zip(planet, us)))
text(p(0.62, 3.7)[0], p(0, 3.7)[1], "planet", "start", RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
