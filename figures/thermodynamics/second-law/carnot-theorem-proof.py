"""Proof of Carnot's theorem: an engine X better than a reversible one, coupled to the reversible engine R run backwards.
Used by content/thermodynamics/second-law/carnot-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/carnot-theorem-proof.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 280
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def arrow(x1, y1, x2, y2, color, width=3):
    """Straight arrow (horizontal or vertical) with a filled head."""
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    bx, by = x2 - 9 * dx, y2 - 9 * dy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"/>')
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 6 * dy:.1f},{by - 6 * dx:.1f} '
               f'{bx + 6 * dy:.1f},{by + 6 * dx:.1f}" fill="{color}"/>')


def box(x, y, w, h, fill, label):
    """Reservoir: a filled rectangle with its label in the middle."""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}"/>')
    text(x + w / 2, y + h / 2 + 4.5, label)


def circle(x, y, label, dashed=False):
    """Cyclic device; dashed outline for one that cannot exist."""
    dash = ' stroke-dasharray="5 3"' if dashed else ""
    out.append(f'<circle cx="{x}" cy="{y}" r="24" fill="white" stroke="{INK}" stroke-width="1.5"{dash}/>')
    text(x, y + 5, label)


ETA_X, ETA_R, QH = 0.60, 0.50, 1000    # supposed engine, reversible engine (600 K, 300 K), heat (J)
WX, WR = ETA_X * QH, ETA_R * QH
WARM, COLD = "#f1d9d3", "#d6e2ec"

text(200, 18, "X drives R backwards", extra=' font-weight="bold"')
box(20, 32, 390, 32, WARM, "hot reservoir, 600 K")
box(20, 234, 390, 32, COLD, "cold reservoir, 300 K")
arrow(80, 64, 80, 125, RED)
circle(80, 149, "X", dashed=True)
arrow(80, 173, 80, 234, BLUE)
arrow(290, 125, 290, 64, RED)
circle(290, 149, "R")
arrow(290, 234, 290, 173, BLUE)
out.append(f'<path d="M104 149H180" stroke="{INK}" stroke-width="3"/><circle cx="180" cy="149" r="4"/>')
arrow(180, 149, 266, 149, INK)
arrow(180, 149, 180, 200, GREEN)
text(90, 98, f"{QH} J", RED, "start")
text(90, 208, f"{QH - WX:.0f} J", BLUE, "start")
text(300, 98, f"{QH} J", RED, "start")
text(300, 208, f"{QH - WR:.0f} J", BLUE, "start")
text(142, 139, f"{WX:.0f} J")
text(222, 139, f"{WR:.0f} J")
text(190, 192, f"{WX - WR:.0f} J left", GREEN, "start")

out.append(f'<path d="M430 30V270" stroke="{INK}" stroke-opacity=".3"/>')
text(545, 18, "net effect", extra=' font-weight="bold"')
box(450, 32, 190, 32, WARM, "hot: unchanged")
box(450, 234, 190, 32, COLD, "cold: loses heat")
circle(500, 149, "X + R", dashed=True)
arrow(500, 234, 500, 173, BLUE)
arrow(524, 149, 610, 149, GREEN)
text(510, 208, f"{(QH - WR) - (QH - WX):.0f} J", BLUE, "start")
text(566, 139, f"{WX - WR:.0f} J work", GREEN)
text(545, 98, "forbidden by Kelvin–Planck", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
