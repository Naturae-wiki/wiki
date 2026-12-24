"""Orbit of a star in the plane of a galaxy with a flat rotation curve.

The orbit is integrated numerically in the potential V0^2 ln R (V0 = 220 km/s), starting at 8 kpc with the angular
momentum of a circular orbit there plus an outward velocity of 40 km/s. Left: the orbit seen from outside over
four radial periods, a rosette. Right: the same orbit seen by an observer who turns at the star's mean rate, for one
radial period, compared with the ellipse of the epicycle approximation.
Used by content/astrophysics/galaxies/galactic-dynamics.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/galaxies/star-orbit-epicycle.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 330
V0, RG, U = 220.0, 8.0, 40.0            # km/s, kpc, km/s
OMEGA = V0 / RG                         # km/s/kpc; time unit kpc/(km/s) = 978 Myr
KAPPA = sqrt(2) * OMEGA                 # flat rotation curve
L = RG * V0


def rhs(s):
    r, vr, phi = s
    return (vr, L * L / r**3 - V0**2 / r, L / r**2)


def integrate(t_end, n):
    """Fourth-order Runge-Kutta; returns lists of t, R, phi."""
    s, h, res = (RG, U, 0.0), t_end / n, [(0.0, RG, 0.0)]
    for i in range(n):
        k1 = rhs(s)
        k2 = rhs([a + h / 2 * b for a, b in zip(s, k1)])
        k3 = rhs([a + h / 2 * b for a, b in zip(s, k2)])
        k4 = rhs([a + h * b for a, b in zip(s, k3)])
        s = tuple(a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(s, k1, k2, k3, k4))
        res.append(((i + 1) * h, s[0], s[2]))
    return res


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def curve(pts, color, dash="", width=1.8):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
               f'stroke="{color}" stroke-width="{width}"{d}/>')


PERIOD = 2 * pi / KAPPA
# --- Left: rosette ---
CX, CY, S = 165, 172, 13.0
orbit = integrate(4 * PERIOD, 1600)
rs = [r for _, r, _ in orbit]
print(f"R from {min(rs):.2f} to {max(rs):.2f} kpc; radial period {PERIOD * 977.8:.0f} Myr, turn {2 * pi / OMEGA * 977.8:.0f} Myr")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{RG * S}" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
curve([(CX + S * r * cos(p), CY - S * r * sin(p)) for _, r, p in orbit[::10]], RED)
out.append(f'<circle cx="{CX}" cy="{CY}" r="4"/>')
text(CX, CY + 22, "centre")
text(CX, 22, "seen from outside", extra=' font-weight="bold"')
text(CX, H - 8, "dotted: circle of 8 kpc")

# --- Right: epicycle; x forward along the rotation, y outward ---
EX, EY, E = 420, 172, 60.0
one = integrate(1.2 * PERIOD, 480)
last = next(i for i in range(200, 480) if one[i][1] < RG <= one[i + 1][1])   # one exact radial period
part = (RG - one[last][1]) / (one[last + 1][1] - one[last][1])
t_true, turned = (one[last][k] + part * (one[last + 1][k] - one[last][k]) for k in (0, 2))
MEAN = turned / t_true
print(f"true radial period {t_true / PERIOD:.4f} of the epicyclic one; mean rotation {MEAN / OMEGA:.4f} Omega")
rel = [(r * sin(p - MEAN * t), r * cos(p - MEAN * t) - RG) for t, r, p in one[:last + 2]]
curve([(EX - E * x, EY - E * y) for x, y in rel[::8] + rel[-1:]], RED, width=2.2)
X = U / KAPPA
curve([(EX - E * 2 * OMEGA / KAPPA * X * (cos(2 * pi * i / 60) - 1), EY - E * X * sin(2 * pi * i / 60)) for i in range(61)],
      BLUE, "6 4")
print(f"epicycle: radial amplitude {X:.2f} kpc, along the orbit {2 * OMEGA / KAPPA * X:.2f} kpc")
print("closing error of the exact loop (kpc):", round(rel[-1][0], 3), round(rel[-1][1], 3))
text(507, 22, "turning with its mean rotation", extra=' font-weight="bold"')
out.append(f'<path d="M350 {H - 40}h{E}M350 {H - 44}v8M{350 + E} {H - 44}v8" stroke="{INK}" fill="none"/>')
text(350 + E / 2, H - 48, "1 kpc")
text(600, 60, "outward ↑", color=INK)
text(600, 80, "← rotation", color=INK)
text(425, H - 8, "solid: computed", color=RED)
text(570, H - 8, "dashed: epicycle", color=BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
