"""Splitting of an initial bump, and the domain of dependence.

Left: d'Alembert's solution for u(x,0) = A exp(-x^2/a^2), a = 0.5 m, released from rest, c = 100 m/s,
at three times. Right: the x-t plane with the two characteristics through a point P.

Used by content/differential-equations/partial-differential-equations/wave-equation.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/dalembert-split-and-domain.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


A0, C = 0.5, 100.0
u = lambda x, t: 0.5 * (exp(-((x - C * t) / A0) ** 2) + exp(-((x + C * t) / A0) ** 2))
px = lambda x: 176 + 62 * x
for t, base, color, dash in ((0.0, 262, INK, ""), (0.005, 176, BLUE, "7 3"), (0.01, 98, RED, "")):
    path(f"M{px(-2.1):.1f} {base}H{px(2.1):.1f}", INK, 0.7)
    line([(px(i / 14), base - 62 * u(i / 14, t)) for i in range(-29, 30)], color, 2.2, dash)
    if t < 0.01:
        text(px(-2.1), base - 8, f"t = {1000 * t:g} ms", "start", color)
    else:
        text(px(0), base - 36, f"t = {1000 * t:g} ms", color=color)
for s in (-1, 1):   # arrows showing the motion of the two halves
    x0 = px(s * 1.0)
    path(f"M{x0 - 14 * s:.1f} 56h{28 * s}m{-6 * s} -4l{6 * s} 4l{-6 * s} 4", RED, 1.4)
text(px(1), 48, "c", color=RED)
text(px(-1), 48, "c", color=RED)
path("".join(f"M{px(x):.1f} 262v4" for x in range(-2, 3)))
for x in range(-2, 3):
    text(px(x), 280, str(x).replace("-", "−"))
text(px(0), 300, f"position x (m)")
text(px(0), 20, "a bump released from rest splits in two")

# --- Right: characteristics ---
qx = lambda x: 500 + 54 * x
qy = lambda t: 262 - 17 * t      # t in ms
path(f"M{qx(-2.4):.1f} 262H{qx(2.6):.1f}m-6 -4l6 4l-6 4M{qx(-2.4):.1f} 262V40m-4 6l4 -6l4 6")
X, T = 0.3, 10.0                  # the point P, in m and ms
a, b = X - 0.1 * T, X + 0.1 * T
path(f"M{qx(a):.1f} 262L{qx(X):.1f} {qy(T):.1f}L{qx(b):.1f} 262z", "none", 0, fill=BLUE, extra=' fill-opacity="0.15"')
line([(qx(a), 262), (qx(X), qy(T))], BLUE, 2)
line([(qx(b), 262), (qx(X), qy(T))], BLUE, 2, "7 4")
line([(qx(a), 262), (qx(b), 262)], BLUE, 5)
out.append(f'<circle cx="{qx(X):.1f}" cy="{qy(T):.1f}" r="4.5" fill="{RED}"/>')
text(qx(X), qy(T) - 12, f"P = (x, t)", color=RED)
text(qx(X), 218, "only these")
text(qx(X), 234, "data reach P")
text(qx(a) - 2, 280, f"x − ct")
text(qx(b) + 2, 280, f"x + ct")
text(qx(-1.05), 160, "slope 1/c", "end", BLUE)
text(qx(1.55), 160, "slope −1/c", "start", BLUE)
text(qx(2.6), 300, "position x", "end")
text(qx(-2.4) + 8, 48, f"time t", "start")
text(500, 20, "domain of dependence of a point P")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
