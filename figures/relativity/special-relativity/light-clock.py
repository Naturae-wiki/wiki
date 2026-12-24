"""The light clock and the Lorentz factor.

Left: a light clock (two mirrors a distance L apart) at rest, where the pulse goes straight up and
down, and the same clock moving to the right at speed v, where the pulse follows the two sides of
a triangle. Light has the same speed c in both frames, so the longer path takes a longer time.
Right: the Lorentz factor gamma = 1 / sqrt(1 - v^2/c^2) against v/c, with the speeds 0.98 c and
0.995 c marked.
Used by content/relativity/special-relativity/postulates-of-special-relativity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/light-clock.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 320
MIR = 46                      # half width of a mirror, pixels
YT, YB = 70, 230              # pixel rows of the top and bottom mirrors (so L = 160 px)
# Right panel: plot box and ranges.
PX0, PX1, PY0, PY1 = 470, 690, 270, 40
G_MAX = 12.0


def text(x, y, s, colour=INK, size=13, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{st}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.6, dash="", head=False):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    marker = ' marker-end="url(#h)"' if head else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{extra}{marker}/>')


def mirrors(xc, colour=INK, dash="", half=MIR):
    return [seg(xc - half, YT, xc + half, YT, colour, 4, dash), seg(xc - half, YB, xc + half, YB, colour, 4, dash)]


def gx(b):
    return PX0 + (PX1 - PX0) * b


def gy(g):
    return PY0 - (PY0 - PY1) * (g - 1) / (G_MAX - 1)


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    'font-family="sans-serif">',
    f'<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
    f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>',
]
# Clock at rest.
x = 80
parts += mirrors(x)
parts += [seg(x - 6, YB - 4, x - 6, YT + 6, RED, 2, head=True), seg(x + 6, YT + 4, x + 6, YB - 6, RED, 2, head=True),
          text(x, 32, "at rest"), text(x - 14, 155, "L", INK, 14, "end", True),
          text(x, 262, "time 2L/c", RED, 13)]
# Moving clock: mirrors at three instants (faint at the start and end), pulse along the triangle.
xa, xb, xc = 190, 280, 370
parts += mirrors(xa, "#b9b2aa", "4 3", 34) + mirrors(xc, "#b9b2aa", "4 3", 34) + mirrors(xb, half=34)
parts += [seg(xa, YB, xb - 3, YT + 3, RED, 2, head=True), seg(xb, YT, xc - 3, YB - 3, RED, 2, head=True),
          seg(xb, YT, xb, YB, INK, 1, "3 3"),
          text(xb, 32, "moving at speed v →"),
          text(xb + 6, 160, "L", INK, 14, "start", True),
          text((xa + xb) / 2 - 20, 150, "ct/2", RED, 13, "end", True),
          seg(xa, 250, xb, 250, BLUE, 1.4), seg(xa, 245, xa, 255, BLUE, 1.4), seg(xb, 245, xb, 255, BLUE, 1.4),
          text((xa + xb) / 2, 268, "vt/2", BLUE, 13, italic=True),
          text(xb, 292, "time t = 2L / (c √(1 − v²/c²))", RED, 13)]
# Right panel: gamma against v/c.
parts += [seg(PX0, PY0, PX1 + 8, PY0), seg(PX0, PY0, PX0, PY1 - 8)]
for b in (0, 0.5, 1.0):
    parts += [seg(gx(b), PY0, gx(b), PY0 + 5), text(gx(b), PY0 + 19, f"{b:g}", INK, 12)]
for g in (1, 5, 10):
    parts += [seg(PX0 - 5, gy(g), PX0, gy(g)), text(PX0 - 9, gy(g) + 4, f"{g}", INK, 12, "end")]
parts += [text((PX0 + PX1) / 2, PY0 + 38, "v / c", INK, 13, italic=True),
          text(PX0 - 30, PY1 + 30, "γ", INK, 15, "end", True),
          seg(gx(1), PY0, gx(1), PY1, INK, 1, "2 4")]
pts = []
b = 0.0
while b < 0.9961:
    pts.append(f"{gx(b):.1f},{gy(1 / sqrt(1 - b * b)):.1f}")
    b += 0.05 if b < 0.8 else (0.01 if b < 0.95 else 0.002)
parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
for b, shape in ((0.98, "circle"), (0.995, "square")):
    g = 1 / sqrt(1 - b * b)
    cx, cy = gx(b), gy(g)
    if shape == "circle":
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{OCHRE}"/>')
    else:
        parts.append(f'<rect x="{cx - 4.5:.1f}" y="{cy - 4.5:.1f}" width="9" height="9" fill="{OCHRE}"/>')
    parts.append(text(cx - 10, cy + 4, f"{b:g} c: γ = {g:.1f}", OCHRE, 12, "end"))
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
