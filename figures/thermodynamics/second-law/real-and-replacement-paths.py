"""Two irreversible processes (left) and the reversible paths between the same end states used to
compute the entropy change (right): a free expansion, and a hot copper block dropped in a lake.
Used by content/thermodynamics/second-law/entropy-change-in-irreversible-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/real-and-replacement-paths.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def rect(x, y, w, h, fill="none", color=INK, extra=""):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{color}"{extra}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.5, extra=""):
    """Straight arrow with a filled head."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
               f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="{color}"/>')


def num(v, d=0):
    """Number with an explicit sign (a true minus)."""
    return "0" if abs(v) < 0.5 * 10 ** -d else ("+" if v > 0 else "−") + f"{abs(v):.{d}f}"


BOLD = ' font-weight="bold"'

R, C = 8.314, 385.0                 # gas constant; heat capacity of 1 kg of copper (J/K)
TB, TL = 400.0, 290.0               # block and lake (K)
text(165, 18, "what really happens", RED, extra=BOLD)
text(495, 18, "reversible replacement", GREEN, extra=BOLD)
path("M330 8V392M20 196H640", INK, 1, ' stroke-opacity=".3"')

# Gas: free expansion (left), slow isothermal expansion on a bath (right)
DOTS = [(0.12, 0.2), (0.35, 0.62), (0.55, 0.15), (0.8, 0.4), (0.2, 0.85), (0.68, 0.8), (0.9, 0.1), (0.45, 0.4)]


def gas(x, y, w, h):
    out.extend(f'<circle cx="{x + 5 + a * (w - 10):.1f}" cy="{y + 5 + b * (h - 10):.1f}" r="3" fill="{BLUE}"/>' for a, b in DOTS)


for y, w in ((36, 80), (102, 160)):
    rect(85, y, 160, 46, extra=' stroke-width="2"')
    gas(85, y, w, 46)
path("M165 36V82", INK, 2)
text(205, 63, "vacuum")
arrow(165, 84, 165, 100, INK, 2)
text(165, 168, "Q = 0, W = 0, same T")
text(165, 186, "surroundings unchanged", extra=' font-size="11"')

path("M415 46V92H575V46M415 46H575", INK, 2)
gas(415, 46, 80, 46)
rect(495, 48, 8, 42, "#c9c4bd")
path("M560 48V90", INK, 1.2, ' stroke-dasharray="4 3"')
arrow(507, 69, 552, 69, INK, 2)
rect(405, 114, 180, 24, "#f1d9d3")
text(495, 131, "bath at the same T")
arrow(455, 114, 455, 94, RED, 3)
text(466, 108, "Q = nRT ln 2", RED, "start")
text(495, 162, "gas: ΔS = Q/T = nR ln 2")
text(495, 182, f"{R * log(2):.2f} J/K for 1 mol", GREEN, extra=BOLD)

# Copper block: one jump (left), many small steps (right)
rect(50, 312, 230, 32, "#d6e2ec")
text(165, 332, "lake, 290 K")
rect(133, 222, 64, 44, "#f1d9d3")
text(165, 248, "400 K")
arrow(165, 268, 165, 310, RED, 4)
text(177, 284, f"{C * (TB - TL) / 1000:.2f} kJ, all", RED, "start", ' font-size="11"')
text(177, 299, "received at 290 K", RED, "start", ' font-size="11"')
text(165, 366, "lake: ΔS = Q/290 K")
text(165, 385, f"{num(C * (TB - TL) / TL, 1)} J/K", BLUE, extra=BOLD)

N = 6
temps = [TB - (TB - TL) * i / (N - 1) for i in range(N)]
for i, t in enumerate(temps):
    x = 366 + i * 46
    rect(x, 312, 40, 32, "#f1d9d3" if t > 345 else "#d6e2ec")
    text(x + 20, 332, f"{t:.0f}", extra=' font-size="11"')
    arrow(x + 20, 268, x + 20, 310, RED, 1.6)
rect(366, 236, 40, 30, "#f1d9d3")
rect(596, 236, 40, 30, "#d6e2ec")
text(386, 255, "400")
text(616, 255, "290")
arrow(412, 251, 590, 251, INK, 1.6)
text(501, 226, "block passed along many baths (K)")
text(501, 366, "block: ΔS = C ln(290/400)")
text(501, 385, f"{num(C * log(TL / TB), 1)} J/K", BLUE, extra=BOLD)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
