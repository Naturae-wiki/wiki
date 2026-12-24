"""Faraday's law: a square loop pulled at constant speed through a region of magnetic field.

Loop side 0.10 m, field 0.50 T into the page over a width of 0.30 m, speed 2.0 m/s. Top: the loop
entering, inside and leaving, with the induced current. Below: flux (positive into the page) and
emf (positive clockwise) = -dflux/dt, against the position of the leading edge, on the same scale.
Used by content/electromagnetism/induction/faradays-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/induction/loop-through-field-region.py
"""
from math import atan2, cos, sin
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


def into_page(x, y, r=7, color=INK):
    c = r * 0.7
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    path(f"M{x - c:.1f} {y - c:.1f}L{x + c:.1f} {y + c:.1f}M{x - c:.1f} {y + c:.1f}L{x + c:.1f} {y - c:.1f}", color)


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


SIDE, B, WIDTH, SPEED = 0.10, 0.50, 0.30, 2.0          # m, T, m, m/s


def px(x):
    return 185 + 1000 * x


def flux(x):
    """Flux in Wb when the leading edge is at x: B times the overlap of loop and region."""
    return B * SIDE * max(0, min(x, WIDTH) - max(x - SIDE, 0))


def emf(x, h=1e-6):
    return -(flux(x + h) - flux(x - h)) / (2 * h) * SPEED


# --- Top: field region and three positions of the loop ---
path(f"M{px(0):.0f} 30H{px(WIDTH):.0f}V180H{px(0):.0f}z", BLUE, 1, "3 3", BLUE)
for i in range(6):
    for y in (42, 105, 168):
        into_page(px(0.025 + 0.05 * i), y, 4, BLUE)
for lead, sense, name in ((0.05, -1, "entering"), (0.20, 0, "inside"), (0.35, 1, "leaving")):
    x0, x1 = px(lead - SIDE), px(lead)
    path(f"M{x0:.0f} 55H{x1:.0f}V155H{x0:.0f}z", width=3)
    if sense:                                          # +1 clockwise, -1 anticlockwise
        xm = (x0 + x1) / 2
        arrow(xm - 14 * sense, 55, xm + 14 * sense, 55, RED, 3, 12)
        arrow(xm + 14 * sense, 155, xm - 14 * sense, 155, RED, 3, 12)
    text((x0 + x1) / 2, 198, name)
text(118, 88, "current", "end", RED)
text(118, 105, "anticlockwise", "end", RED)
text(545, 88, "current", "start", RED)
text(545, 105, "clockwise", "start", RED)
text(px(0.15), 20, "B into the page", color=BLUE)
arrow(545, 140, 600, 140)
text(572, 160, "v", italic=True)

# --- Below: flux and emf against the leading edge ---
XS = [-0.05, 0, 0.1, 0.3, 0.4, 0.45]
for x in (0, 0.1, 0.3, 0.4):
    path(f"M{px(x):.0f} 212V412", "#a79f97", 1, "3 4")
F0, E0 = 285, 365                                      # rows of zero flux and zero emf
path(f"M{px(-0.05):.0f} 215V{F0}H{px(0.45):.0f}M{px(-0.05):.0f} 320V410M{px(-0.05):.0f} {E0}H{px(0.45):.0f}", width=1)
poly([(px(x), F0 - 60 * flux(x) / 0.005) for x in XS], color=BLUE, width=2.4)
path(f"M{px(-0.05):.0f} {E0}" + "".join(
    f"H{px(a):.0f}V{E0 - 36 * emf((a + b) / 2) / 0.1:.1f}" for a, b in zip(XS[1:], XS[2:])) + f"H{px(0.45):.0f}", RED, 2.4)
for v, y in (("5", F0 - 60), ("0", F0), ("0.1", E0 - 36), ("0", E0), ("−0.1", E0 + 36)):
    text(px(-0.05) - 8, y + 5, v, "end", size=13)
text(55, F0 - 34, "flux", color=BLUE)
text(55, F0 - 17, "(mWb)", color=BLUE)
text(50, E0 - 4, "emf", color=RED)
text(50, E0 + 13, "(V)", color=RED)
for x in (0, 0.1, 0.3, 0.4):
    text(px(x), 428, f"{100 * x:.0f}", size=13)
text(px(0.2), 448, "position of the leading edge (cm)")
write(660, 460)
