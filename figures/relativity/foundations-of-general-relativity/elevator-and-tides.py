"""Einstein's elevator, and why the equivalence is only local.

(a) A closed box resting on the Earth: a released ball falls with acceleration g.
(b) The same box far from any mass, pushed by a rocket with acceleration g: the ball
    lags behind the floor in exactly the same way, so no local experiment tells (a) from (b).
(c) A large box falling freely towards the Earth: each ball falls towards the Earth's
    centre, so two balls side by side drift together and two balls one above the other
    drift apart, twice as fast for the same spacing. These tidal motions do not go away
    in any frame, which is what makes real gravity differ from acceleration over large
    regions.
Used by content/relativity/foundations-of-general-relativity/equivalence-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/elevator-and-tides.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 330
out = []


def line(x1, y1, x2, y2, colour=INK, width=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
               f'stroke="{colour}" stroke-width="{width}"{d}/>')


def arrow(x1, y1, x2, y2, colour=INK, width=1.8, dash=None):
    line(x1, y1, x2, y2, colour, width, dash)
    ang = math.atan2(y2 - y1, x2 - x1)
    pts = [(x2, y2)] + [(x2 - 9 * math.cos(ang + s), y2 - 9 * math.sin(ang + s)) for s in (0.4, -0.4)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
               + f'" fill="{colour}"/>')


def text(x, y, s, colour=INK, size=13, anchor="middle", style=""):
    st = f' font-style="{style}"' if style else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{st}>{s}</text>')


def ball(x, y, colour=BLUE, r=7):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}"/>')


def box(x, y, w, h):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2"/>')


# (a) box on the Earth
bx, by, bw, bh = 40, 70, 150, 170
box(bx, by, bw, bh)
out.append(f'<path d="M {bx - 20} {by + bh + 12} Q {bx + bw / 2} {by + bh - 8} {bx + bw + 20} {by + bh + 12} '
           f'L {bx + bw + 20} {by + bh + 22} L {bx - 20} {by + bh + 22} Z" '
           f'fill="{GREEN}" fill-opacity="0.25" stroke="{GREEN}" stroke-width="1.5"/>')
text(bx + bw / 2, by + bh + 42, "Earth", GREEN)
ball(bx + bw / 2, by + 60)
arrow(bx + bw / 2, by + 72, bx + bw / 2, by + 125, RED)
text(bx + bw / 2 + 10, by + 108, "g", RED, 14, "start", "italic")
text(bx + bw / 2, 40, "(a) at rest on the Earth")

# (b) rocket in empty space
bx = 280
box(bx, by, bw, bh)
for i in range(3):  # exhaust
    fx = bx + 45 + 30 * i
    out.append(f'<path d="M {fx - 8} {by + bh} L {fx} {by + bh + 34} L {fx + 8} {by + bh} Z" '
               f'fill="{OCHRE}" fill-opacity="0.6" stroke="{OCHRE}"/>')
ball(bx + bw / 2, by + 60)
arrow(bx + bw / 2, by + 72, bx + bw / 2, by + 125, RED)
text(bx + bw / 2 + 10, by + 108, "g", RED, 14, "start", "italic")
arrow(bx + bw + 22, by + bh - 20, bx + bw + 22, by + 30, INK, 2, "5 3")
text(bx + bw + 30, by + 26, "a = g", INK, 13, "start", "italic")
text(bx + bw / 2, 40, "(b) rocket, no gravity")
text(235, by + bh / 2 + 5, "same", INK, 13)

# (c) large freely falling box with tidal motion
cx0, cy0 = 600, 160         # box centre
earth = (600, 560)          # Earth's centre, below the panel
bw2, bh2 = 170, 170
box(cx0 - bw2 / 2, cy0 - bh2 / 2, bw2, bh2)
text(cx0, 40, "(c) large box in free fall")
for (px, py), col in [((cx0 - 45, cy0), BLUE), ((cx0 + 45, cy0), BLUE),
                      ((cx0, cy0 - 45), RED), ((cx0, cy0 + 45), RED)]:
    ball(px, py, col, 6)
# relative (tidal) accelerations: horizontal pair inward, vertical pair outward, twice as long
arrow(cx0 - 37, cy0, cx0 - 23, cy0, BLUE, 1.8)
arrow(cx0 + 37, cy0, cx0 + 23, cy0, BLUE, 1.8)
arrow(cx0, cy0 - 53, cx0, cy0 - 81, RED, 1.8, "4 2")
arrow(cx0, cy0 + 53, cx0, cy0 + 81, RED, 1.8, "4 2")
# lines towards the Earth's centre
for px in (cx0 - 45, cx0 + 45):
    t = (H - 25 - cy0) / (earth[1] - cy0)
    line(px, cy0 + 8, px + t * (earth[0] - px), cy0 + t * (earth[1] - cy0), INK, 1, "2 3")
text(cx0, H - 10, "to the Earth's centre", INK, 12)
out.insert(0, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
              'font-family="sans-serif">')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
