"""On-axis intensity behind a circular hole and behind a circular disc, from Fresnel zones.

A plane wave of wavelength 500 nm falls on a screen; the observation point is on the axis,
z = 1 m behind it. Summing the Huygens-Fresnel wavelets with the obliquity factor set to 1
gives, for a hole of radius a, I / I0 = 4 sin^2(k (s - z) / 2) with s = sqrt(z^2 + a^2),
where I0 is the intensity with no screen. For an opaque disc of radius a the same sum gives
I / I0 = 1 for every a (the bright spot of Poisson and Arago). The top axis counts Fresnel
zones, N = a^2 / (lambda z).
Used by content/optics/wave-optics/huygens-fresnel-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/on-axis-aperture-and-disc.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LAM, Z = 500e-9, 1.0
K = 2 * math.pi / LAM
W, H = 640, 360
X0, X1, Y0, Y1 = 70, 610, 290, 60
A_HI, I_HI = 2.0, 5.4  # mm, relative intensity

gx = lambda a_mm: X0 + (X1 - X0) * a_mm / A_HI
gy = lambda i: Y0 - (Y0 - Y1) * i / I_HI


def hole(a_mm):
    a = a_mm * 1e-3
    s = math.sqrt(Z * Z + a * a)
    return 4 * math.sin(K * (s - Z) / 2) ** 2


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(X0, Y0, X1 + 6, Y0), seg(X0, Y0, X0, Y1 - 6), seg(X0, Y1, X1, Y1, INK, 0.8)]
for i in range(5):
    a = i * 0.5
    parts += [seg(gx(a), Y0, gx(a), Y0 + 4), text(gx(a), Y0 + 17, f"{a:g}", INK, 11)]
for n in range(0, 9):
    a = math.sqrt(n * LAM * Z) * 1e3
    if a <= A_HI:
        parts += [seg(gx(a), Y1, gx(a), Y1 - 4), text(gx(a), Y1 - 8, f"{n}", INK, 11)]
        if n:
            parts.append(seg(gx(a), Y1, gx(a), Y0, INK, 0.6, "1 4"))
for v in range(0, 5):
    parts += [seg(X0 - 4, gy(v), X0, gy(v)), text(X0 - 8, gy(v) + 4, f"{v}", INK, 11, "end")]
parts += [text((X0 + X1) / 2, Y0 + 38, "radius of the hole or disc, a (mm)", INK, 12),
          text((X0 + X1) / 2, Y1 - 26, "number of Fresnel zones, N", INK, 12),
          text(X0 - 40, (Y0 + Y1) / 2, "on-axis intensity, I / I\u2080", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 40} {(Y0 + Y1) / 2})"')]
pts = [f"{gx(A_HI * j / 300):.1f},{gy(hole(A_HI * j / 300)):.1f}" for j in range(301)]
parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
parts.append(seg(X0, gy(1), X1, gy(1), BLUE, 2.2, "8 4"))
ly = gy(4.9)
parts += [seg(X0 + 20, ly, X0 + 50, ly, RED, 2.2),
          text(X0 + 56, ly + 4, "circular hole", RED, 12, "start"),
          seg(X0 + 170, ly, X0 + 200, ly, BLUE, 2.2, "8 4"),
          text(X0 + 206, ly + 4, "opaque disc (Arago spot)", BLUE, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
