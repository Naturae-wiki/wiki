"""Entropy of 1 mol of a monatomic ideal gas against temperature (logarithmic axis).

Straight lines of constant volume, with the four basic processes drawn as moves on the chart.
Used by content/thermodynamics/second-law/entropy-of-an-ideal-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/ideal-gas-entropy-lines.py
"""
from math import log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


R = 8.314
CV = 1.5 * R
Y0, Y1 = 275, 25
TMIN, TMAX, SMIN, SMAX = 140.0, 1500.0, -12.0, 32.0


def s(t, v):
    """Entropy relative to the state 300 K, 10 L."""
    return CV * log(t / 300) + R * log(v / 10)


def at(t, y):
    return 62 + log(t / TMIN) / log(TMAX / TMIN) * 440, Y0 - (y - SMIN) / (SMAX - SMIN) * (Y0 - Y1)


path(f"M62 {Y1 - 6}V{Y0}H506")
for t in (150, 300, 600, 1200):
    x = at(t, 0)[0]
    path(f"M{x:.1f} {Y0}v4")
    text(x, Y0 + 18, str(t))
for y in (-10, 0, 10, 20, 30):
    yy = at(TMIN, y)[1]
    path(f"M62 {yy:.1f}h-4")
    text(54, yy + 4, str(y).replace("-", "−"), INK, "end")
for v, dash in ((10, ""), (20, "7 4"), (40, "2 3")):
    curve([at(150, s(150, v)), at(1200, s(1200, v))], INK, 1.5, dash)
    x, y = at(1200, s(1200, v))
    text(x + 6, y + 4, f"{v} L", INK, "start")

A = at(300, 0)


def move(t1, v1, t2, v2, color):
    arrow(*at(t1, s(t1, v1)), *at(t2, s(t2, v2)), color, 3)


move(300, 10, 300, 20, RED)
move(300, 10, 600, 20, BLUE)
move(300, 10, 480, 10, GREEN)
T_AD = 960 / 2 ** (2 / 3)
move(960, 10, T_AD, 20, OCHRE)
dot(*A, INK, 5)
text(A[0] + 5, A[1] + 18, "A", INK, "start")
KEY = [("1", RED, "isothermal"), ("2", BLUE, "isobaric"), ("3", GREEN, "isochoric"), ("4", OCHRE, "adiabatic")]
SPOTS = [(300, 2.0, -12), (520, 8.2, 0), (430, 0.9, 6), (850, 15.6, 0)]
for (n, color, _), (t, y, dx) in zip(KEY, SPOTS):
    px, py = at(t, y)
    text(px + dx, py, n, color, extra=' font-weight="bold" font-size="14"')
for i, (n, color, name) in enumerate(KEY):
    text(556, 170 + 22 * i, n, color, "start", ' font-weight="bold" font-size="14"')
    text(572, 170 + 22 * i, name, color, "start")
text(284, Y0 + 40, "temperature (K, logarithmic scale)")
text(0, 0, "entropy relative to A (J/K)", extra=f' transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
