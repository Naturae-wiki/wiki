"""Two boxes in contact, pushed along a smooth floor by a 30 N force.

Top: the situation. Bottom: the horizontal forces on each box drawn separately, to scale; the two
contact forces are a third-law pair.
Used by content/mechanics/newtonian-dynamics/newtons-laws.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/pushed-boxes-third-law.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 330


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def line(d, color=INK, width=1.0, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>'


def poly(points, color=INK, width=2.0, dash=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color=INK, width=2.0, dash=""):
    """Arrow from (x, y) with components (dx, dy) in pixels; dy > 0 points down."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    bx, by = x + dx - 9 * ux, y + dy - 9 * uy
    head = f"{x + dx:.1f},{y + dy:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} {bx + 4 * uy:.1f},{by - 4 * ux:.1f}"
    return (line(f"M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
            + f'<polygon points="{head}" fill="{color}"/>')


def dot(x, y, color=INK, r=5.0, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

PUSH, MA, MB = 30.0, 4.0, 2.0                   # N, kg, kg
ACC = PUSH / (MA + MB)                          # common acceleration, m/s^2
CONTACT = MB * ACC                              # force between the boxes, N
S = 4.0                                         # pixels per newton


def box(x, y, w, h, label, color, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" fill-opacity="0.12" '
            f'stroke="{color}" stroke-width="1.6"{style}/>' + text(x + w / 2, y + h / 2 + 4, label, color, "middle"))


# --- Top: both boxes together ---
out.append(text(16, 20, "the two boxes together"))
out.append(line("M150 118H520", INK, 1.2))
out.append(box(270, 38, 100, 80, "A, 4 kg", RED))
out.append(box(370, 58, 70, 60, "B, 2 kg", BLUE))
out.append(arrow(270 - S * PUSH, 78, S * PUSH, 0, INK, 2.6))
out.append(text(270 - S * PUSH, 68, "push, 30 N"))
out.append(arrow(458, 48, 50, 0, GREEN, 1.6, "5 3"))
out.append(text(514, 52, f"{it('a')} = {ACC:.0f} m/s²", GREEN))

# --- Bottom: one diagram per box ---
out.append(text(16, 160, "each box alone (horizontal forces only)"))
out.append(box(170, 180, 100, 80, "A, 4 kg", RED))
out.append(arrow(170 - S * PUSH, 220, S * PUSH, 0, INK, 2.6))
out.append(text(170 - S * PUSH, 210, "push, 30 N"))
out.append(arrow(270 + S * CONTACT, 230, -S * CONTACT, 0, BLUE, 2.6))
out.append(text(276, 216, "B on A, 10 N", BLUE))
out.append(box(470, 200, 70, 60, "B, 2 kg", BLUE))
out.append(arrow(470 - S * CONTACT, 230, S * CONTACT, 0, RED, 2.6))
out.append(text(464, 216, "A on B, 10 N", RED, "end"))
out.append(line("M290 238V256H450V238", INK, 1, "3 3"))
out.append(text(370, 272, "third-law pair", anchor="middle"))
out.append(text(220, 290, f"(30 − 10) N / 4 kg = {(PUSH - CONTACT) / MA:.0f} m/s²", RED, "middle"))
out.append(text(520, 290, f"10 N / 2 kg = {CONTACT / MB:.0f} m/s²", BLUE, "middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
