"""What the Kelvin-Planck statement forbids and what it allows, with the numbers of the page's example.
Used by content/thermodynamics/second-law/kelvin-planck-statement.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/kelvin-planck-allowed-forbidden.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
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


TH, TC, WORK = 298.0, 278.0, 20.0     # warm and deep sea water (K), wanted work (MW)
QH = WORK * TH / (TH - TC)            # least heat needed by a reversible engine
QC = QH - WORK
WARM, COLD = "#f1d9d3", "#d6e2ec"

text(110, 18, "impossible", RED, extra=' font-weight="bold"')
text(330, 18, "possible: two reservoirs", GREEN, extra=' font-weight="bold"')
text(550, 18, "possible: not a cycle", GREEN, extra=' font-weight="bold"')
out.append(f'<path d="M220 30V290M440 30V290" stroke="{INK}" stroke-opacity=".3"/>')

# 1. A cyclic engine with a single reservoir
box(20, 34, 180, 32, WARM, "sea, 298 K")
arrow(90, 66, 90, 128, RED)
circle(90, 152, "cycle", dashed=True)
arrow(114, 152, 190, 152, INK)
text(100, 102, f"{WORK:.0f} MW", RED, "start")
text(152, 142, f"{WORK:.0f} MW")
text(110, 210, "all the heat becomes work,")
text(110, 227, "nothing else changes")
out.append(f'<path d="M66 128l48 48M114 128l-48 48" stroke="{RED}" stroke-width="2.5"/>')

# 2. An engine between two reservoirs
box(240, 34, 180, 32, WARM, "surface water, 298 K")
arrow(310, 66, 310, 128, RED)
circle(310, 152, "cycle")
arrow(334, 152, 412, 152, INK)
arrow(310, 176, 310, 238, BLUE)
box(240, 238, 180, 32, COLD, "deep water, 278 K")
text(320, 102, f"{QH:.0f} MW", RED, "start")
text(373, 142, f"{WORK:.0f} MW")
text(320, 212, f"{QC:.0f} MW", BLUE, "start")

# 3. A single isothermal expansion
box(460, 238, 180, 32, WARM, "reservoir, 298 K")
arrow(485, 238, 485, 196, RED)
text(495, 222, "heat", RED, "start")
out.append(f'<rect x="506" y="130" width="88" height="64" fill="{OCHRE}" fill-opacity=".25"/>'
           f'<rect x="506" y="162" width="88" height="32" fill="{OCHRE}" fill-opacity=".3"/>'
           f'<path d="M506 90V194H594V90" fill="none" stroke="{INK}" stroke-width="2"/>'
           f'<rect x="507" y="122" width="86" height="8" fill="{INK}"/>'
           f'<path d="M507 162H593" stroke="{INK}" stroke-dasharray="5 3"/>')
arrow(550, 120, 550, 62, INK)
text(560, 78, "work = heat", INK, "start")
text(550, 150, "gas, after")
text(550, 183, "gas, before")
text(550, 52, "the gas ends in a new state")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
