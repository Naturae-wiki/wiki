"""Ampere's law at work: the loop that gives the field of a solenoid, and the field of a thick wire.

Left: section of a long solenoid. The current comes out of the page along the top row and goes in
along the bottom row, so the field inside points right; only the lower side of the dashed loop
contributes to the circulation. Right: field of a straight wire of radius a with uniform current,
in units of its surface value: r/a inside, a/r outside.
Used by content/electromagnetism/magnetostatics/amperes-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/solenoid-loop-and-thick-wire.py
"""
from math import atan2, cos, sin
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


def into_page(x, y, r=7, color=INK):
    c = r * 0.7
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    path(f"M{x - c:.1f} {y - c:.1f}L{x + c:.1f} {y + c:.1f}M{x - c:.1f} {y + c:.1f}L{x + c:.1f} {y - c:.1f}", color)


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


# --- Left: solenoid section ---
for i in range(11):
    x = 40 + 26 * i
    out_of_page(x, 100, 9, RED)
    into_page(x, 220, 9, RED)
for y in (138, 160, 182):
    arrow(36, y, 306, y, BLUE, 1.6)
text(22, 165, "B", color=BLUE, italic=True)
L0, L1, YT, YB = 105, 235, 62, 149              # loop encloses 5 turns
path(f"M{L0} {YT}H{L1}V{YB}H{L0}z", GREEN, 2.4, "7 4")
arrow(160, YB, 186, YB, GREEN, 2.4, 11)
arrow(186, YT, 160, YT, GREEN, 2.4, 11)
arrow(L1, 125, L1, 116, GREEN, 2.4, 11)
arrow(L0, 78, L0, 87, GREEN, 2.4, 11)
text(170, 52, "length ℓ", color=GREEN)
text(270, 72, "B = 0", color=BLUE)
text(170, 22, "Long solenoid, cut along its axis")
text(170, 262, "top: current out of the page")
text(170, 281, "bottom: current into the page")

# --- Right: field of a thick wire ---
X0, Y0, SX, SY = 390, 238, 60, 160
path(f"M{X0} 60H{X0 + SX}V{Y0}H{X0}z", "none", 0, "", RED)
path(f"M{X0} 50V{Y0}H{X0 + 4.2 * SX:.0f}", width=1)
path("".join(f"M{X0 + k * SX} {Y0}v4" for k in range(5))
     + "".join(f"M{X0} {Y0 - f * SY:.0f}h-4" for f in (0, 0.5, 1)), width=1)
for k in range(5):
    text(X0 + k * SX, Y0 + 19, str(k), size=13)
for f, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    text(X0 - 8, Y0 - f * SY + 5, s, "end", size=13)
curve = [(0, 0)] + [(r, 1 / r) for r in (1 + i / 20 for i in range(61))]
poly([(X0 + SX * r, Y0 - SY * b) for r, b in curve], color=BLUE, width=2.4)
text(X0 + 0.5 * SX, 54, "wire", color=RED)
text(X0 + 0.55 * SX, Y0 - 22, "∝ r", "start", BLUE)
text(X0 + 1.75 * SX, Y0 - 0.68 * SY, "∝ 1/r", "start", BLUE)
text(X0 + 2 * SX, Y0 + 42, "distance from the axis, r/a")
text(X0 + 2 * SX - 8, 22, "Thick wire: field / surface field")
write(660, 295)
