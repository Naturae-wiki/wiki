"""Velocity map and rotation curve of a model disk galaxy.

Left: lines of equal velocity along the line of sight for a disk tilted by 60 degrees (V sin i
cos phi = constant), out to 30 kpc. Right: rotation curve of the same model: an exponential disk
of 3.5e10 solar masses and scale length 2.7 kpc (Freeman's formula, Bessel functions integrated
numerically) plus a pseudo-isothermal halo with core radius 5 kpc and limiting speed 160 km/s.
Used by content/astrophysics/galaxies/galaxy-rotation-curves.md.
Run: python figures/astrophysics/galaxies/rotation-curve-disk-and-halo.py
"""
from math import atan, cos, cosh, exp, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 340
G = 4.30092e-6                      # kpc (km/s)^2 / solar mass
M, RD, A, VH = 3.5e10, 2.7, 5.0, 160.0
RMAX, TILT = 30.0, radians(60)
X0, X1, Y0, Y1 = 375, 645, 280, 40


def bessel_i(n, y, steps=200):
    return sum(exp(y * cos(t)) * cos(n * t) for t in ((k + 0.5) * pi / steps for k in range(steps))) / steps


def bessel_k(n, y, steps=400, top=12.0):
    h = top / steps
    return h * sum(exp(-y * cosh(t)) * cosh(n * t) for t in ((k + 0.5) * h for k in range(steps)))


def v_disk(r):
    y = r / (2 * RD)
    return sqrt(2 * G * M / RD * y * y * (bessel_i(0, y) * bessel_k(0, y) - bessel_i(1, y) * bessel_k(1, y)))


def v_halo(r):
    return VH * sqrt(1 - A / r * atan(r / A))


RS = [0.4 + i * (RMAX - 0.4) / 50 for i in range(51)]
DISK, HALO = [v_disk(r) for r in RS], [v_halo(r) for r in RS]
TOTAL = [hypot(a, b) for a, b in zip(DISK, HALO)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
               + f'" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


# --- Left: velocity map ---
CX, CY, S = 160, 165, 4.6
out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{RMAX * S:.1f}" ry="{RMAX * S * cos(TILT):.1f}" '
           f'fill="{INK}" fill-opacity="0.07" stroke="{INK}"/>')
out.append(f'<path d="M{CX} {CY - RMAX * S * cos(TILT):.1f}v{2 * RMAX * S * cos(TILT):.1f}" stroke="{INK}"/>')
for level in (40, 80, 120):
    for side, color, dash in ((1, RED, ""), (-1, BLUE, "6 4")):
        half = []
        for r, v in zip(RS, TOTAL):
            c = level / (v * sin(TILT))
            if c <= 1:
                half.append((r * c * S, r * sqrt(1 - c * c) * S * cos(TILT)))
        pts = [(CX + side * x, CY - y) for x, y in reversed(half)] + [(CX + side * x, CY + y) for x, y in half]
        line(pts, color, dash, 1.8)
for level, dx in ((40, 43), (80, 82), (120, 120)):
    text(CX + dx, CY - 78 + (level - 40) * 0.25 - (4 if level < 100 else -8), f"+{level}", color=RED)
    text(CX - dx, CY - 78 + (level - 40) * 0.25 - (4 if level < 100 else -8), f"−{level}", color=BLUE)
text(CX, CY - 78, "0")
text(CX, 24, "velocity along the line of sight (km/s)")
text(CX - 85, 262, "approaching", color=BLUE)
text(CX + 85, 262, "receding", color=RED)
text(CX, 300, "disk tilted by 60°, radius 30 kpc")


# --- Right: rotation curve ---
def px(r):
    return X0 + r / RMAX * (X1 - X0)


def py(v):
    return Y0 - v / 200 * (Y0 - Y1)


for vals, color, dash, w in ((TOTAL, INK, "", 2.6), (DISK, RED, "7 4", 2), (HALO, BLUE, "2 3", 2.2)):
    line([(px(r), py(v)) for r, v in zip(RS, vals)], color, dash, w)
ticks = "".join(f"M{px(r):.1f} {Y0}v5" for r in (0, 10, 20, 30))
ticks += "".join(f"M{X0} {py(v):.1f}h-5" for v in (0, 50, 100, 150, 200))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for r in (0, 10, 20, 30):
    text(px(r), Y0 + 20, str(r))
for v in (0, 50, 100, 150, 200):
    text(X0 - 8, py(v) + 5, str(v), "end")
text((X0 + X1) / 2, Y0 + 42, "distance from the centre (kpc)")
text(X0 - 35, 24, "orbital speed (km/s)", "start")
text(px(21), py(171), "total")
text(px(24), py(118), "dark halo", color=BLUE)
text(px(24.5), py(62), "visible disk", color=RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print([round(v, 1) for v in (v_disk(5.8), v_disk(30), v_halo(30))])
