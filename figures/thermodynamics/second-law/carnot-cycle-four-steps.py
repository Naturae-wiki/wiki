"""The four steps of a Carnot cycle as piston positions, drawn to scale for the page's example.
Used by content/thermodynamics/second-law/carnot-cycle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/carnot-cycle-four-steps.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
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


R = 8.314
TH, TC, GAMMA, N = 600.0, 300.0, 5 / 3, 1.0        # 1 mol of a monatomic ideal gas
V1, V2 = 10.0, 20.0                                # litres
V3 = V2 * (TH / TC) ** (1 / (GAMMA - 1))
V4 = V1 * (TH / TC) ** (1 / (GAMMA - 1))
QH, QC = N * R * TH * log(V2 / V1), N * R * TC * log(V3 / V4)
BASE, S = 222, 2.4                                 # pixel row of the cylinder floor, pixels per litre

STEPS = [("1 → 2  isothermal", V1, V2, "hot"), ("2 → 3  adiabatic", V2, V3, "ins"),
         ("3 → 4  isothermal", V3, V4, "cold"), ("4 → 1  adiabatic", V4, V1, "ins")]
for i, (title, va, vb, kind) in enumerate(STEPS):
    x = 18 + 162 * i                               # left wall of the cylinder
    ya, yb = BASE - S * va, BASE - S * vb
    text(x + 60, 18, title)
    text(x + 60, 36, "expansion" if vb > va else "compression")
    out.append(f'<rect x="{x}" y="{yb:.1f}" width="90" height="{BASE - yb:.1f}" fill="{OCHRE}" fill-opacity=".25"/>')
    out.append(f'<path d="M{x} 62V{BASE}H{x + 90}V62" fill="none" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<rect x="{x + 1}" y="{yb - 7:.1f}" width="88" height="7" fill="{INK}"/>')
    out.append(f'<path d="M{x + 1} {ya:.1f}H{x + 89}" stroke="{INK}" stroke-dasharray="5 3"/>')
    arrow(x + 102, ya, x + 102, yb, INK, 2)
    text(x + 96, ya + (14 if vb > va else -6), f"{va:.0f} L", INK, "start", ' font-size="11"')
    text(x + 96, yb + (-6 if vb > va else 14), f"{vb:.0f} L", INK, "start", ' font-size="11"')
    if kind == "ins":
        ticks = "".join(f"M{x + 6 * k} {BASE + 13}l6 -11" for k in range(15))
        out.append(f'<path d="{ticks}M{x} {BASE + 13}h90" stroke="{INK}" stroke-width="1"/>')
        text(x + 45, BASE + 32, "insulated, Q = 0")
        text(x + 45, BASE + 50, "600 K → 300 K" if vb > va else "300 K → 600 K")
    else:
        hot = kind == "hot"
        color = RED if hot else BLUE
        out.append(f'<rect x="{x}" y="{BASE + 36}" width="90" height="24" fill="{"#f1d9d3" if hot else "#d6e2ec"}" '
                   f'stroke="{INK}"/>')
        text(x + 45, BASE + 53, f"{TH if hot else TC:.0f} K")
        arrow(x + 16, BASE + (35 if hot else 3), x + 16, BASE + (3 if hot else 35), color)
        text(x + 26, BASE + 23, f"{QH if hot else QC:.0f} J {'in' if hot else 'out'}", color, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
