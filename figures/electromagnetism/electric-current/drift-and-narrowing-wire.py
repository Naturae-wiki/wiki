"""Current density: how drifting carriers give a current, and why J grows where a wire narrows.

Left: the carriers that cross a tilted surface element dA in a time dt fill an oblique prism with
slanted side v dt, whose volume is dA v dt cos(theta). Right: flow lines in a conductor that
narrows to half its width; for a round wire the area falls to a quarter and J grows fourfold.
Used by content/electromagnetism/electric-current/current-density.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electric-current/drift-and-narrowing-wire.py
"""
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=14, sub="", italic=False):
    """Text; an optional subscript follows a one-letter symbol (anchor start or middle)."""
    slant = ' font-style="italic"' if italic else ""
    if sub:
        x -= (0.3 * size + 3 * len(sub)) if anchor == "middle" else 0
        anchor = "start"
        out.append(f'<text x="{x + 0.66 * size:.1f}" y="{y + 4:.1f}" fill="{color}" font-size="{size - 3}">{sub}</text>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' fill-opacity="0.15"' if fill != "none" else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def poly(points, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), **kw)


def arrow(x0, y0, x1, y1, color=INK, width=2, head=9):
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * cos(a), y1 - head * sin(a)
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    p, q = 0.42 * head * sin(a), 0.42 * head * cos(a)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


# --- Left: oblique prism of carriers that cross dA during dt ---
SIDE = 140                       # v dt in pixels
TILT = 30 * pi / 180             # angle between the normal of dA and the drift
HALF = 62                        # half length of the trace of dA
cx, cy = 218, 150                # centre of dA
tx, ty = sin(TILT), cos(TILT)    # along the trace of dA (pixel axes, y down)
top, bot = (cx - HALF * tx, cy - HALF * ty), (cx + HALF * tx, cy + HALF * ty)
path(f"M{top[0]:.1f} {top[1]:.1f}h{-SIDE}L{bot[0] - SIDE:.1f} {bot[1]:.1f}h{SIDE}z", INK, 1.2, "5 3", BLUE)
poly([top, bot], width=3)
for a in (0.22, 0.55, 0.88):                      # carriers, placed on a grid inside the prism
    for b in (0.18, 0.5, 0.82):
        x = top[0] + a * (bot[0] - top[0]) - SIDE + b * SIDE
        y = top[1] + a * (bot[1] - top[1])
        dot(x, y, 4, BLUE)
        arrow(x, y, x + 24, y, BLUE, 1.5, 6)
arrow(cx, cy, cx + 72 * cos(TILT), cy - 72 * sin(TILT), RED)
arrow(cx, cy, cx + 84, cy, BLUE)
path(f"M{cx + 40} {cy}A40 40 0 0 0 {cx + 40 * cos(TILT):.1f} {cy - 40 * sin(TILT):.1f}")
text(cx + 51, cy - 9, "θ", italic=True)
text(cx + 72, cy - 42, "n", color=RED, italic=True)
text(cx + 84, cy + 20, "v", color=BLUE, sub="d", italic=True)
text(bot[0] + 8, bot[1] + 8, "dA", "start")
y = bot[1] + 22
arrow(bot[0] - SIDE / 2, y, bot[0] - SIDE, y, INK, 1.2, 6)
arrow(bot[0] - SIDE / 2, y, bot[0], y, INK, 1.2, 6)
text(bot[0] - SIDE / 2 - 8, y + 19, "v", sub="d", italic=True)
text(bot[0] - SIDE / 2 + 6, y + 19, "dt", "start")
text(165, 24, "Carriers crossing dA in a time dt")

# --- Right: conductor that narrows from half width 60 to 30 ---
X0, X1, YC = 370, 645, 150


def half_width(x):
    """Smooth step from 60 to 30 pixels, centred at x = 505."""
    s = min(max((x - 455) / 100, 0), 1)
    return 60 - 30 * s * s * (3 - 2 * s)


xs = [X0 + 5 * i for i in range(int((X1 - X0) / 5) + 1)]
for f in (-1, 1):
    poly([(x, YC + f * half_width(x)) for x in xs], width=2.5)
for f in (-0.75, -0.25, 0.25, 0.75):              # each line keeps the same fraction of the width
    poly([(x, YC + f * half_width(x)) for x in xs], color=BLUE, width=1)
    arrow(385, YC + f * 60, 407, YC + f * 60, BLUE, 2.4, 8)
    arrow(560, YC + f * 30, 640, YC + f * 30, BLUE, 2.4, 8)
text(400, 232, "area A")
text(400, 252, "J", color=BLUE)
text(600, 232, "area A/4")
text(600, 252, "4" + "J", color=BLUE)
text(507, 24, "Same current I through every section")
write(660, 270)
