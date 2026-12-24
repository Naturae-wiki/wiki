"""Three ways of moving 1000 J between a freezer and a kitchen, with the total entropy change of each.
Used by content/thermodynamics/second-law/clausius-statement.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/clausius-statement-cases.py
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


TH, TC, Q = 295.0, 255.0, 1000.0       # kitchen, freezer (K), heat (J)
W_REAL = 400.0                         # work used by the refrigerator (J)
WARM, COLD = "#f1d9d3", "#d6e2ec"


def ledger(x, ds):
    sign = "+" if ds > 0 else "−"
    text(x, 268, f"ΔS = {sign}{abs(ds):.2f} J/K", GREEN if ds > 0 else RED)


for x, title, color in ((110, "happens by itself", GREEN), (330, "impossible", RED),
                        (550, "possible, with work", GREEN)):
    text(x, 18, title, color, extra=' font-weight="bold"')
    box(x - 90, 32, 180, 32, WARM, "kitchen, 295 K")
    box(x - 90, 212, 180, 32, COLD, "freezer, 255 K")
out.append(f'<path d="M220 30V275M440 30V275" stroke="{INK}" stroke-opacity=".3"/>')

arrow(110, 64, 110, 212, RED)
text(122, 142, "1000 J", RED, "start")
ledger(110, Q / TC - Q / TH)

arrow(330, 212, 330, 162, BLUE)
arrow(330, 114, 330, 64, RED)
circle(330, 138, "cycle", dashed=True)
out.append(f'<path d="M306 114l48 48M354 114l-48 48" stroke="{RED}" stroke-width="2.5"/>')
text(342, 193, "1000 J", BLUE, "start")
text(342, 93, "1000 J", RED, "start")
ledger(330, Q / TH - Q / TC)

arrow(530, 212, 530, 162, BLUE)
arrow(530, 114, 530, 64, RED, 4.2)
circle(530, 138, "cycle")
arrow(630, 138, 554, 138, INK)
text(542, 193, "1000 J", BLUE, "start")
text(542, 93, f"{Q + W_REAL:.0f} J", RED, "start")
text(597, 128, f"{W_REAL:.0f} J")
text(597, 157, "work")
ledger(550, (Q + W_REAL) / TH - Q / TC)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
