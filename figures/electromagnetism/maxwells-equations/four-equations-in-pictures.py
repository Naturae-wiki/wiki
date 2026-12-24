"""The four Maxwell equations in vacuum, one picture each.

Gauss: field lines leave a surface round a charge. Magnetic Gauss: every line that enters a closed
surface leaves it (lines of an ideal dipole, r = L sin^2(theta), cut by a circle). Faraday: a field
B growing out of the page goes with E in clockwise circles. Ampere-Maxwell: a current, or a field E
growing, out of the page goes with B in anticlockwise circles.
Used by content/electromagnetism/maxwells-equations/maxwells-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/four-equations-in-pictures.py
"""
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=14, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' fill-opacity="0.15"' if fill != "none" else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def poly(points, close="", **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close, **kw)


def head(x, y, a, color=INK, size=9):
    """Arrowhead with its tip at (x, y), pointing at angle a (pixel axes, y downwards)."""
    bx, by = x - size * cos(a), y - size * sin(a)
    p, q = 0.42 * size * sin(a), 0.42 * size * cos(a)
    out.append(f'<path d="M{x:.1f} {y:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=9, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 0.8 * size * cos(a):.1f} {y1 - 0.8 * size * sin(a):.1f}", color, width, dash)
    head(x1, y1, a, color, size)


def circle(x, y, r, color=INK, width=1.5, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def out_of_page(x, y, r=7, color=INK):
    circle(x, y, r, color)
    circle(x, y, 1.5, color, 1, color)


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


CX, CY = (85, 415), (82, 232)                # centres of the pictures
TX = 100                                     # from a centre to its text


def caption(cx, cy, title, lines, color):
    text(cx + TX - 6, cy - 34, title, "start", color, 15)
    for i, s in enumerate(lines):
        text(cx + TX - 6, cy - 8 + 20 * i, s, "start", size=13)


def swirl(cx, cy, r, color, sense, dash=""):
    """Circle with four arrowheads; sense +1 is anticlockwise as seen on the page."""
    circle(cx, cy, r, color, 2, dash=dash)
    for k in range(4):
        a = k * pi / 2 + pi / 4
        head(cx + r * cos(a) + sense * 4 * sin(a), cy + r * sin(a) - sense * 4 * cos(a), a - sense * pi / 2, color, 10)


# --- Gauss's law ---
cx, cy = CX[0], CY[0]
for k in range(8):
    a = k * pi / 4 + pi / 8
    arrow(cx + 13 * cos(a), cy + 13 * sin(a), cx + 66 * cos(a), cy + 66 * sin(a), RED, 1.8)
circle(cx, cy, 42, INK, 1.6, dash="5 4")
circle(cx, cy, 11, RED, 2)
path(f"M{cx - 5} {cy}h10M{cx} {cy - 5}v10", RED, 2)
caption(cx, cy, "Gauss", ("flux of E out", "= charge inside / ε₀"), RED)

# --- no magnetic charges ---
cx, cy = CX[1], CY[0]
for side in (-1, 1):
    for L in (34, 66):
        poly([(cx + side * L * sin(t)**3, cy - L * sin(t)**2 * cos(t)) for t in (i * pi / 40 for i in range(41))],
             color=BLUE, width=1.8)
        head(cx + side * L, cy + 5, pi / 2, BLUE)
arrow(cx, cy + 14, cx, cy - 16, INK, 3, 11)
circle(cx + 34, cy, 22, INK, 1.6, dash="5 4")
caption(cx, cy, "Gauss, magnetic", ("flux of B out", "= 0, always"), BLUE)

# --- Faraday ---
cx, cy = CX[0], CY[1]
for dx in (-13, 13):
    for dy in (-13, 13):
        out_of_page(cx + dx, cy + dy, 7, BLUE)
swirl(cx, cy, 36, RED, -1)
swirl(cx, cy, 60, RED, -1)
caption(cx, cy, "Faraday", ("B grows out of the page:", "E circles clockwise"), RED)

# --- Ampere-Maxwell ---
cx, cy = CX[1], CY[1]
out_of_page(cx, cy, 11, INK)
swirl(cx, cy, 34, BLUE, 1)
swirl(cx, cy, 58, BLUE, 1)
caption(cx, cy, "Ampere-Maxwell", ("current out of the page,", "or E growing that way:", "B circles anticlockwise"), BLUE)
write(680, 305)
