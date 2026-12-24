"""Force between two equal charges read off the plane halfway between them.

Field lines in a plane through the charges (integrated numerically), and on the mid-plane arrows
whose length is the computed stress eps0 E^2 / 2 acting on the right half: for opposite charges
the lines cross the plane and pull, for equal charges they run along it and push.
Used by content/electromagnetism/maxwells-equations/maxwell-stress-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/stress-on-midplane.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def line(points, color=INK, width=1.8, dash="", close=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def head(x, y, a, color=INK, size=9):
    """Arrowhead with its tip at (x, y), pointing at angle a (pixel axes, y downwards)."""
    bx, by, p, q = x - size * cos(a), y - size * sin(a), 0.4 * size * sin(a), 0.4 * size * cos(a)
    out.append(f'<path d="M{x:.1f} {y:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=9):
    a = atan2(y1 - y0, x1 - x0)
    line([(x0, y0), (x1 - 0.8 * size * cos(a), y1 - 0.8 * size * sin(a))], color, width)
    head(x1, y1, a, color, size)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def axes(x0, y0, x1, y1, xt, yt):
    """Frame from (x0, y0) bottom left to (x1, y1) top right; ticks as (pixel, label)."""
    line([(x0, y1), (x0, y0), (x1, y0)], width=1.2)
    for x, s in xt:
        line([(x, y0), (x, y0 + 4)], width=1.2)
        text(x, y0 + 18, s)
    for y, s in yt:
        line([(x0, y), (x0 - 4, y)], width=1.2)
        text(x0 - 7, y + 4.5, s, "end")


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


S = 52            # pixels per half-distance between the charges
YC, HX, HY = 150, 2.75, 2.35


def field(x, y, q1):
    """Field of q1 at (-1, 0) and of +1 at (1, 0)."""
    a, b = hypot(x + 1, y) ** 3, hypot(x - 1, y) ** 3
    return q1 * (x + 1) / a + (x - 1) / b, q1 * y / a + y / b


def trace(x, y, q1, sign):
    pts, step = [(x, y)], 0.03
    for _ in range(2000):
        ex, ey = field(x, y, q1)
        n = hypot(ex, ey)
        mx, my = x + sign * step / 2 * ex / n, y + sign * step / 2 * ey / n
        ex, ey = field(mx, my, q1)
        n = hypot(ex, ey)
        x, y = x + sign * step * ex / n, y + sign * step * ey / n
        if abs(x) > HX or abs(y) > HY or hypot(x + 1, y) < 0.1:
            break
        pts.append((x, y))
    return pts[::8] + [pts[-1]]


def panel(xc, q1, title, note):
    def P(p):
        return xc + S * p[0], YC - S * p[1]
    for k in range(6):
        th = pi * (k + 0.5) / 6
        pts = trace(1 + 0.12 * cos(th), 0.12 * sin(th), q1, 1)
        both = [pts]
        if q1 > 0:
            both.append([(-x, y) for x, y in pts])
        elif abs(pts[-1][0] + 1) > 0.3:
            both.append([(-x, y) for x, y in pts])
        for n, run in enumerate(both):
            i = max(1, min(len(run) // 2, 6))
            for m in (1, -1):
                q = [P((x, m * y)) for x, y in run]
                line(q, INK, 1.1)
                (xa, ya), (xb, yb) = q[i - 1], q[i]
                back = pi if q1 < 0 and n == 1 else 0
                head((xa + xb) / 2, (ya + yb) / 2, atan2(yb - ya, xb - xa) + back, INK, 7)
    line([P((0, 2.3)), P((0, -2.3))], BLUE, 2, "7 4")
    for s in (-1.8, -1.35, -0.9, -0.45, 0, 0.45, 0.9, 1.35, 1.8):
        ex, ey = field(0, s, q1)
        t = (ex * ex + ey * ey) * (10.5 if q1 < 0 else 70)     # pixels
        if t > 9:
            x, y = P((0, s))
            # traction on the right half, seen from the left: pull to the left, push to the right
            arrow(x, y, x + (-t if q1 < 0 else t), y, RED, 2.6, 8)
    for x, q in ((-1, q1), (1, 1)):
        cx, cy = P((x, 0))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>')
        text(cx, cy + 5, "+" if q > 0 else "−", size=16)
    text(xc, 18, title)
    text(xc, 294, note, color=RED)


panel(165, -1, "opposite charges", "lines cross the plane: tension")
panel(495, 1, "equal charges", "lines run along the plane: pressure")
write(660, 308)
