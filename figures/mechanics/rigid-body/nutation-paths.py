"""Path traced by the axis of the same fast top for four ways of launching it.

Used by content/mechanics/rigid-body/precession-and-nutation.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/nutation-paths.py
"""
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s, sub=""):
    """Italic symbol, with an optional upright subscript."""
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, w=1.5, dash="", fill="none"):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>'


def arrow(a, b, color=INK, w=2, dash="", head=9):
    """Arrow from pixel a to pixel b, with a filled head."""
    t = atan2(b[1] - a[1], b[0] - a[0])
    h = min(head, 0.6 * hypot(b[0] - a[0], b[1] - a[1]))
    base = (b[0] - h * cos(t), b[1] - h * sin(t))
    s = 0.42 * h
    tri = (b, (base[0] - s * sin(t), base[1] + s * cos(t)), (base[0] + s * sin(t), base[1] - s * cos(t)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tri)
    return line([a, base], color, w, dash) + f'<polygon points="{pts}" fill="{color}"/>'


def curve_arrow(pts, color=INK, w=1.5, dash=""):
    """Curve through pixel points, with a head on its last stretch."""
    return line(pts[:-1], color, w, dash) + arrow(pts[-2], pts[-1], color, w, head=1e-6) + arrow(
        pts[-4], pts[-1], color, 0.1, head=8)


def save(out, w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


W, H = 660, 370
G, I3, I1, W3, TH0 = 0.1 * 9.81 * 0.05, 8e-5, 3e-4, 200, radians(30)   # G = M g l, SI units
P = I3 * W3
A = I1 * cos(TH0)
SLOW = (P - sqrt(P * P - 4 * A * G)) / (2 * A)      # exact slow steady precession rate
SCALE, X0 = 13.0, 118                               # pixels per degree of arc


def path(rate0, t_end=0.45, n=4500):
    """Axis direction (theta, phi) from the exact equations, by a fourth-order Runge-Kutta step."""
    pphi = I1 * rate0 * sin(TH0) ** 2 + P * cos(TH0)

    def d(y):
        fd = (pphi - P * cos(y[0])) / (I1 * sin(y[0]) ** 2)
        return (y[1], fd * fd * sin(y[0]) * cos(y[0]) - P * fd * sin(y[0]) / I1 + G * sin(y[0]) / I1, fd)

    y, h, out = (TH0, 0.0, 0.0), t_end / n, [(TH0, 0.0)]
    for _ in range(n):
        a = d(y)
        b = d([q + h / 2 * k for q, k in zip(y, a)])
        c = d([q + h / 2 * k for q, k in zip(y, b)])
        e = d([q + h * k for q, k in zip(y, c)])
        y = tuple(q + h / 6 * (k + 2 * m + 2 * r + s) for q, k, m, r, s in zip(y, a, b, c, e))
        out.append((y[0], y[2]))
    return out


ROWS = [(-3.0, 48, RED, "", "pushed", "backwards"), (0.0, 178, INK, "", "released", "from rest"),
        (1.6, 266, BLUE, "7 3", "pushed", "forwards"), (SLOW, 322, GREEN, "2 3", "just the", "steady rate")]
out = [text(X0, 18, "start"), arrow((X0 + 250, 14), (X0 + 330, 14), INK, 1.5),
       text(X0 + 240, 18, "precession", anchor="end")]
for rate, y0, color, dash, l1, l2 in ROWS:
    pts = [(X0 + SCALE * f * 180 / pi * sin(TH0), y0 + SCALE * (t - TH0) * 180 / pi) for t, f in path(rate)[::36]]
    pts = [p for p in pts if p[0] < W - 8]
    out.append(line([(X0 - 26, y0), (W - 8, y0)], INK, 0.6, "1 4"))
    out.append(line(pts, color, 2, dash))
    out.append(f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="4" fill="{color}"/>')
    out.append(text(8, y0 + 2, l1, color) + text(8, y0 + 17, l2, color))
out.append(arrow((X0 - 12, 184), (X0 - 12, 226), INK, 1.2, head=7))
out.append(text(X0 - 18, 226, "down", anchor="end"))
out.append(line([(X0, 352), (X0 + 5 * SCALE, 352)], INK, 2))
out.append(text(X0 + 5 * SCALE + 8, 356, "5° of arc; dotted lines: tilt of 30°"))
save(out, W, H)
