"""What the Ricci tensor measures: the volume of a small ball of freely falling particles.

A ball of particles is released at rest in the tidal field of a body of uniform density rho: just
outside the surface (vacuum) and inside (particles that fall through the matter unhindered).
Tidal equations x'' = -k x with k = 1/3 on every axis inside, k = 1/3, 1/3, -2/3 outside, and time in
units of 1/sqrt(4 pi G rho). Left: cross sections at time 1. Right: volume against time.
Used by content/relativity/foundations-of-general-relativity/ricci-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/ball-of-free-particles.py
"""
from math import cos, cosh, hypot, sqrt
from pathlib import Path

W, H = 660, 330
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def path(pts, color=INK, width=1.5, dash="", arrow=False, close=False, fill="none"):
    """Polyline through pixel points, optionally with an arrowhead at its end."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s = f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>'
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        s += (f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * ux - 4 * uy:.1f},{y1 - 9 * uy + 4 * ux:.1f} '
              f'{x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}" fill="{color}"/>')
    return s


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" text-anchor="middle">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

R = 56


def ellipse(cx, cy, a, b, color, width, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{extra}/>')


def squeeze(t):
    """Factor of an axis with k = 1/3."""
    return cos(t / sqrt(3))


def stretch(t):
    """Factor of the vertical axis outside, k = -2/3."""
    return cosh(t * sqrt(2 / 3))


# --- Left: the ball before and after ---
CY = 150
for cx, label, v, color, dash in ((85, "in vacuum", stretch(1), BLUE, "7 4"), (245, "inside matter", squeeze(1), RED, "")):
    h, s = R * squeeze(1), R * v
    out.append(ellipse(cx, CY, R, R, INK, 1.2, "2 3"))
    out.append(ellipse(cx, CY, h, s, color, 2.6, dash))
    for sign in (1, -1):                       # relative accelerations, twice as long when stretching
        out.append(path([(cx + sign * 30, CY), (cx + sign * 14, CY)], color, 2, arrow=True))
        y = (10, 42) if v > 1 else (30, 14)
        out.append(path([(cx, CY + sign * y[0]), (cx, CY + sign * y[1])], color, 2, arrow=True))
    out.append(text(cx, 40, label, color))
out.append(text(165, 268, "dotted: at release"))
out.append(text(165, 288, "thick: one time unit later"))


# --- Right: volume against time ---
def q(t, v):
    return 400 + t * 180, 262 - (v - .4) * 340


out += [path([q(0, .4), q(1.32, .4)], arrow=True), path([q(0, .4), q(0, 1.1)], arrow=True)]
for v in (.4, .6, .8, 1):
    out += [path([q(0, v), (395, q(0, v)[1])]), text(390, q(0, v)[1] + 5, f"{v:.1f}", anchor="end")]
for t in (0, .5, 1):
    out += [path([q(t, .4), (q(t, 0)[0], 267)]), text(q(t, 0)[0], 283, f"{t:g}")]
ts = [i / 20 for i in range(25)]
out.append(path([q(t, squeeze(t)**2 * stretch(t)) for t in ts], BLUE, 2.6, "7 4"))
out.append(path([q(t, squeeze(t)**3) for t in ts], RED, 2.6))
out.append(path([q(t, 1 - t * t / 2) for t in ts if t < 1.09], INK, 1.3, "2 3"))
out.append(text(q(.75, 0)[0], q(0, 1.02)[1], "vacuum", BLUE))
out.append(text(q(.62, 0)[0], q(0, .9)[1], "matter", RED, "start"))
out.append(text(q(.62, 0)[0], q(0, .55)[1], "Ricci term", INK, "end"))
out.append(text(515, 315, "time"))
out.append(vtext(350, 160, "volume / initial volume"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
