"""Lorentz force: circular orbits in a magnetic field, and the drift across crossed fields.

The magnetic field points out of the page in both panels. Left: a positive and a negative charge
of equal mass leave the same point with the same velocity; the force q v x B turns them opposite
ways round circles of radius m v / (|q| B). Right: a positive charge released from rest with an
electric field up the page follows a cycloid, x = (E/B)(t - sin(wt)/w), y = (E/B)(1 - cos(wt))/w.
Used by content/electromagnetism/magnetostatics/lorentz-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/orbits-and-crossed-fields.py
"""
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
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


def out_of_page(x, y, r=7, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    dot(x, y, 2, color)


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


# --- Left: two orbits from the same point P with the same velocity (to the right) ---
R, PX, PY = 62, 150, 166
for gx in (30, 270):
    for gy in (60, 113, 166, 219, 272):
        out_of_page(gx, gy, 6)
for side, color, dash, name in ((1, RED, "", "+q"), (-1, BLUE, "7 4", "−q")):
    cy = PY + side * R                      # centre: below P for +q, above P for -q
    out.append(f'<circle cx="{PX}" cy="{cy}" r="{R}" fill="none" stroke="{color}" stroke-width="2"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    dot(PX, cy, 2, color)
    # A second position, 5/8 of a turn after P: velocity is tangent, force points to the centre.
    a = 5 / 8 * 2 * pi
    x, y = PX + R * sin(a), cy - side * R * cos(a)
    vx, vy = cos(a), side * sin(a)
    dot(x, y, 5, color)
    arrow(x, y, x + 46 * vx, y + 46 * vy, INK)
    arrow(x, y, x + 0.62 * (PX - x), y + 0.62 * (cy - y), GREEN)
    text(x + 46 * vx - 11, y + 46 * vy + (4 if side > 0 else 6), "v", italic=True)
    text(x + 0.62 * (PX - x) + 9, y + 0.62 * (cy - y) + (-3 if side > 0 else 14), "F", color=GREEN, italic=True)
    text(PX + R + 8, cy + 5, name, "start", color)
arrow(PX, PY, PX + 60, PY)
dot(PX, PY, 5)
text(PX + 69, PY + 5, "v", italic=True)
text(150, 22, "Same velocity, opposite charges")
text(150, 316, "B out of the page")

# --- Right: cycloid of a charge released from rest, E up, B out of the page ---
OX, OY, SCALE = 350, 224, 14.6              # SCALE = E / (B w) in pixels
for gx in (350, 440, 530, 620):
    for gy in (60, 272):
        out_of_page(gx, gy, 6)
path(f"M{OX - 10} {OY}H645", width=1, dash="4 4")
poly([(OX + SCALE * (p - sin(p)), OY - SCALE * (1 - cos(p))) for p in (6 * pi * i / 120 for i in range(121))],
     color=RED, width=2.2)
dot(OX, OY, 5, RED)
text(OX, OY + 22, "+q", color=RED)
arrow(OX, 172, OX, 112, BLUE)
text(OX + 14, 124, "E", color=BLUE, italic=True)
arrow(440, 150, 560, 150)
text(500, 138, "drift, speed E/B")
text(500, 22, "Crossed electric and magnetic fields")
text(500, 316, "released from rest")
write(660, 330)
