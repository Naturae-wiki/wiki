"""Biot-Savart law: the field of one current element, and the field on the axis of a loop.

Left: an element of a wire with current up the page, the vector R from the element to the field
point P, and the contribution dB, into the page. Right: field on the axis of a circular loop of
radius a, B / B(0) = (1 + (z/a)^2)^(-3/2), with its far form (a/z)^3 dashed.
Used by content/electromagnetism/magnetostatics/biot-savart-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/current-element-and-loop-axis.py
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


def into_page(x, y, r=7, color=INK):
    c = r * 0.7
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    path(f"M{x - c:.1f} {y - c:.1f}L{x + c:.1f} {y + c:.1f}M{x - c:.1f} {y + c:.1f}L{x + c:.1f} {y - c:.1f}", color)


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


# --- Left: element, field point and the angle used in the straight-wire integral ---
WX, PX, PY, EY = 80, 240, 130, 215
poly([(WX, 285), (WX, 45)], width=4, color="#a79f97")
arrow(WX, 75, WX, 42, INK, 3, 11)
text(WX - 16, 52, "I", italic=True)
arrow(WX, EY + 19, WX, EY - 19, RED, 5, 12)
text(WX - 12, EY + 6, "I dℓ", "end", RED)
path(f"M{WX} {PY}H{PX}", dash="4 4", width=1)
text((WX + PX) / 2 + 10, PY - 8, "d", italic=True)
arrow(WX, EY, PX - 9, PY + 9 * (EY - PY) / (PX - WX), BLUE)
text(168, 188, "R", color=BLUE, italic=True)
a = atan2(PX - WX, EY - PY)                 # angle at the element between the wire and R
path(f"M{WX} {EY - 42}A42 42 0 0 1 {WX + 42 * sin(a):.1f} {EY - 42 * cos(a):.1f}")
text(WX + 21, EY - 47, "α", italic=True)
into_page(PX, PY, 8, GREEN)
text(PX, PY - 18, "P")
text(PX + 14, PY + 6, "dB", "start", GREEN)
text(PX - 20, PY + 42, "into the page", "start", GREEN, 13)
text(165, 22, "One element of a straight wire")

# --- Right: on-axis field of a loop ---
X0, Y0, SX, SY = 390, 255, 62, 195
path(f"M{X0} 45V{Y0}H{X0 + 4.1 * SX:.1f}", width=1)
path("".join(f"M{X0 + k * SX} {Y0}v4" for k in range(5))
     + "".join(f"M{X0} {Y0 - f * SY:.1f}h-4" for f in (0, 0.5, 1)), width=1)
for k in range(5):
    text(X0 + k * SX, Y0 + 19, str(k), size=13)
for f, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    text(X0 - 8, Y0 - f * SY + 5, s, "end", size=13)
poly([(X0 + SX * z, Y0 - SY * (1 + z * z) ** -1.5) for z in (i / 20 for i in range(81))], color=RED, width=2.4)
poly([(X0 + SX * z, Y0 - SY * z ** -3) for z in (1 + i / 20 for i in range(61))], color=BLUE, width=2, dash="6 4")
text(X0 + 1.27 * SX, Y0 - 0.62 * SY, "far form (a/z)³", "start", BLUE)
text(X0 + 0.12 * SX, Y0 - 0.33 * SY, "exact", "start", RED)
text(X0 + 2 * SX, Y0 + 40, "distance along the axis, z/a")
text(X0 + 2 * SX - 8, 22, "Loop of radius a: field / field at centre")
write(660, 305)
