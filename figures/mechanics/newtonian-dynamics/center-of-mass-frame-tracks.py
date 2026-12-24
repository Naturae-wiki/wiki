"""One elastic collision seen from the laboratory and from the center-of-mass frame.

A 2 kg body at 3 m/s hits a 1 kg body at rest; in the center-of-mass frame both turn by 90 degrees.
Positions are marked every 0.5 s, from 1 s before to 1 s after the collision.
Used by content/mechanics/newtonian-dynamics/center-of-mass-frame.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/center-of-mass-frame-tracks.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    c, s = cos(a), sin(a)
    line(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * c:.1f} {y1 - 7 * s:.1f}", color, w, dash)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * c + 4 * s:.1f},{y1 - 9 * s - 4 * c:.1f} '
               f'{x1 - 9 * c - 4 * s:.1f},{y1 - 9 * s + 4 * c:.1f}" fill="{color}"/>')

M1, M2 = 2.0, 1.0
U1, U2 = (3.0, 0.0), (0.0, 0.0)                               # laboratory velocities before, m/s
V = tuple((M1 * a + M2 * b) / (M1 + M2) for a, b in zip(U1, U2))   # center of mass
S1, S2 = U1[0] - V[0], U2[0] - V[0]                           # center-of-mass frame, before
AFTER1, AFTER2 = (0.0, S1), (0.0, S2)                         # the same speeds, turned by 90 degrees
TIMES = (-1.0, -0.5, 0.5, 1.0)
SCALE = 52                                                    # pixels per meter


def panel(x0, y0, title, frame):
    """Tracks as seen from a frame moving with velocity (frame, 0) in the laboratory."""
    def at(before, after, t):
        vx, vy = before if t < 0 else after
        return x0 + SCALE * vx * t, y0 - SCALE * vy * t

    lab = [(U1, (AFTER1[0] + V[0], AFTER1[1]), BLUE, "", 7), (U2, (AFTER2[0] + V[0], AFTER2[1]), RED, "6 3", 5)]
    text(x0 + (0 if frame else -12), 20, title, INK, "middle", ' font-weight="bold"')
    cm = [at((V[0] - frame, 0), (V[0] - frame, 0), t) for t in (-1, 1)]
    if cm[0] != cm[1]:
        line(poly(cm), OCHRE, 1.5, "2 3")
    for before, after, color, dash, r in lab:
        before, after = (before[0] - frame, before[1]), (after[0] - frame, after[1])
        if before != (0, 0):
            arrow(*at(before, after, -1), *at(before, after, -0.2), color, 1.5, dash)
        arrow(x0, y0, *at(before, after, 1.32), color, 1.5, dash)
        for t in TIMES:
            x, y = at(before, after, t)
            if t < 0:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{color}" stroke-width="2"/>')
            else:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    for t in (-1, -0.5, 0, 0.5, 1):
        x, y = at((V[0] - frame, 0), (V[0] - frame, 0), t)
        line(f"M{x - 4:.1f} {y - 4:.1f}l8 8m0 -8l-8 8", OCHRE, 1.8)


panel(200, 145, "Laboratory frame", 0.0)
panel(520, 145, "Center-of-mass frame", V[0])
text(40, 125, "2 kg, 3 m/s", BLUE)
text(190, 172, "1 kg, at rest", RED, "end")
text(290, 90, "√5 m/s", BLUE, "end")
text(300, 262, "√8 m/s", RED, "end")
text(462, 125, "1 m/s", BLUE, "end")
text(612, 125, "2 m/s", RED, "middle")
text(534, 84, "1 m/s", BLUE)
text(534, 262, "2 m/s", RED)
y = 316
out.append(f'<circle cx="95" cy="{y - 4}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
text(107, y, "before")
out.append(f'<circle cx="175" cy="{y - 4}" r="6" fill="{INK}"/>')
text(187, y, "after")
line(f"M241 {y - 8}l8 8m0 -8l-8 8", OCHRE, 1.8)
text(256, y, "center of mass", OCHRE)
text(400, y, "marks every 0.5 s")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
