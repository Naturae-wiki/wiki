"""Particles in a line of quadrupoles that alternately focus (F) and defocus (D).

Thin-lens tracking in the horizontal plane. Quadrupoles d = 10 m apart; each trajectory starts
with a different position or angle. Top: focal length 16.7 m, stable (f > d/2). Bottom: focal
length 4.8 m, slightly below the limit d/2 = 5 m, where the oscillation grows without bound.
Used by content/experimental-methods/detectors-and-accelerators/accelerator-physics.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


D, N = 10.0, 16          # spacing (m), number of quadrupoles
XMAX = 6.0               # mm


def X(s):
    return 62 + s / (D * N) * 580


def track(x, xp, f):
    """Positions (m, mm) at each lens; the first lens focuses. xp in mrad."""
    pts = [(-0.4 * D, x - 0.4 * D * xp), (0, x)]
    for k in range(N):
        xp += (-x if k % 2 == 0 else x) / f
        if abs(x + D * xp) > XMAX:                     # stop at the edge of the plot
            t = ((XMAX if xp > 0 else -XMAX) - x) / xp
            pts.append((k * D + t, x + t * xp))
            break
        x += D * xp
        pts.append(((k + 1) * D, x))
    return pts


def lens(s, y0, focusing):
    x, h, w = X(s), 62, 5
    color = BLUE if focusing else RED
    if focusing:
        d = f"M{x:.1f} {y0 - h}Q{x + 2 * w:.1f} {y0} {x:.1f} {y0 + h}Q{x - 2 * w:.1f} {y0} {x:.1f} {y0 - h}Z"
    else:
        d = (f"M{x - w:.1f} {y0 - h}H{x + w:.1f}Q{x - w:.1f} {y0} {x + w:.1f} {y0 + h}"
             f"H{x - w:.1f}Q{x + w:.1f} {y0} {x - w:.1f} {y0 - h}Z")
    out.append(f'<path d="{d}" fill="{color}" fill-opacity="0.25" stroke="{color}"/>')
    text(x, y0 - h - 6, "F" if focusing else "D", color=color)


for y0, f, title in ((115, 1 / 0.06, "f = 16.7 m, above d/2: stable"),
                     (290, 4.8, "f = 4.8 m, below d/2: unstable")):
    text(350, y0 - 86, title)
    for k in range(N):
        lens(k * D, y0, k % 2 == 0)
    path(f"M36 {y0}H648", INK, 0.7, "2 4")
    for (x, xp), color, dash in (((3.0, 0.0), INK, ""), ((0.0, 0.09), GREEN, "7 4"), ((-1.5, -0.08), OCHRE, "2 3")):
        if f < 5:
            x, xp = x / 5, xp / 5
        curve([(X(s), y0 - v / XMAX * 62) for s, v in track(x, xp, f) if s <= D * N], color, 1.9, dash)
    path(f"M34 {y0 - 62}V{y0 + 62}M30 {y0 - 62}h8M30 {y0 + 62}h8")
    vtext(20, y0, "12 mm")
path(f"M{X(0):.1f} 368V376M{X(0):.1f} 372H{X(D):.1f}M{X(D):.1f} 368V376")
text(X(D) + 8, 377, "d = 10 m", "start")
text(400, 377, "distance along the beam line")
save(660, 392)
