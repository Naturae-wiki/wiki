"""Two circular motions and their real forces, with arrows to scale.

Left: conical pendulum at 30 degrees. Right: ball on a string in a vertical circle, with the least speed at the top.

Used by content/mechanics/newtonian-dynamics/dynamics-of-circular-motion.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/circular-motion-forces.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 330
TH = radians(30)            # angle of the conical pendulum from the vertical
L, MG = 190, 88             # left: string length and weight, pixels
R, MG2 = 100, 16            # right: radius and weight, pixels


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Small lowered index."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def line(x1, y1, x2, y2, color=INK, width=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.4, dash=""):
    """Arrow whose tip is exactly at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    h = min(9, 0.6 * n)
    bx, by = x2 - h * ux, y2 - h * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} "
            f"{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}")
    return line(x1, y1, bx, by, color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def rect(x, y, w, h, fill=FILL, stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"/>'


def poly(pts, color, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


# --- Conical pendulum ---
px, py = 130, 28
bx, by = px + L * sin(TH), py + L * cos(TH)
t = MG / cos(TH)
tx, ty = bx - t * sin(TH), by - t * cos(TH)
out.append(line(px - 40, py, px + 40, py, INK, 3) + line(px, py, px, by, INK, 1, "2 4") + line(px, py, bx, by))
out.append(f'<ellipse cx="{px}" cy="{by:.1f}" rx="{L * sin(TH):.1f}" ry="20" fill="none" stroke="{INK}" stroke-dasharray="4 3"/>')
out.append(line(bx, by, bx, ty, BLUE, 1.3, "2 3") + line(bx, ty, tx, ty, BLUE, 1.3, "2 3"))
out.append(arrow(bx, by, tx, ty, BLUE, 3) + arrow(bx, by, bx, by + MG) + arrow(bx, by, tx, by, RED, 2.4, "5 3"))
out.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="8" fill="{FILL}" stroke="{INK}"/>')
out.append(text(px + 6, py + 50, it("θ")) + text(px + 48, py + 66, it("L")))
out.append(text(tx - 8, ty + 22, it("T"), BLUE, "end"))
out.append(text(bx + 8, (by + ty) / 2 + 4, f'{it("T")} cos {it("θ")}', BLUE))
out.append(text(bx + 9, by + MG - 6, it("mg")))
out.append(text(px + 2, by + 38, "net force", RED, "middle") + text(px + 2, by + 53, f'{it("mg")} tan {it("θ")}', RED, "middle"))
out.append(text(px, by + 4, "+", INK, "middle"))
out.append(text(px, 14, "conical pendulum", INK, "middle", ' font-weight="bold"'))

# --- Vertical circle ---
cx, cy = 470, 166
out.append(text(cx, 14, "vertical circle", INK, "middle", ' font-weight="bold"'))
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-dasharray="4 3"/>' + text(cx, cy + 4, "+", INK, "middle"))
#          position       direction of the tension, T / mg
SPOTS = [((cx, cy - R), (0, 1), 0), ((cx + R, cy), (-1, 0), 3), ((cx, cy + R), (0, -1), 6)]
for (x, y), (ux, uy), tn in SPOTS:
    if tn:
        out.append(arrow(x, y, x + ux * tn * MG2, y + uy * tn * MG2, BLUE, 3))
    out.append(arrow(x, y, x, y + MG2))
    out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{FILL}" stroke="{INK}"/>')
out.append(text(cx + 12, cy - R - 10, f'{it("v")}² = {it("gr")},  {it("T")} = 0', INK))
out.append(text(cx + R + 12, cy - 18, f'{it("v")}² = 3{it("gr")}') + text(cx + R + 12, cy - 2, f'{it("T")} = 3{it("mg")}', BLUE))
out.append(text(cx + 14, cy + R + 22, f'{it("v")}² = 5{it("gr")},  ') + text(cx + 84, cy + R + 22, f'{it("T")} = 6{it("mg")}', BLUE))
out.append(text(cx - 8, cy - R + 20, it("mg"), INK, "end") + text(cx + R + 9, cy + 20, it("mg"))
           + text(cx - 9, cy + R + 20, it("mg"), INK, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
