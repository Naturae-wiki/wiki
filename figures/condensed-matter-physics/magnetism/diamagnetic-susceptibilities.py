"""How weak is diamagnetism? Volume susceptibilities on a logarithmic scale.

Bars show -chi (SI volume susceptibility, dimensionless) for common diamagnets, from the
table in Wikipedia's "Diamagnetism" article, with a superconductor (chi = -1, perfect
diamagnet) for comparison. Water and copper sit near 1e-5; the strongest ordinary
diamagnets, bismuth and pyrolytic carbon, are only a few times 1e-4. The scale spans
five decades, and the gap to the superconductor is the point of the figure.
Used by content/condensed-matter-physics/magnetism/diamagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/diamagnetic-susceptibilities.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
DATA = [  # name, -chi
    ("water", 0.91e-5),
    ("copper", 1.0e-5),
    ("graphite", 1.6e-5),
    ("diamond", 2.1e-5),
    ("gold", 3.5e-5),
    ("bismuth", 16.6e-5),
    ("pyrolytic carbon", 40.9e-5),
    ("superconductor", 1.0),
]
W, H = 640, 330
L, R, T = 150, 600, 30
ROW = 30
LOG_MIN, LOG_MAX = -6, 0
sx = lambda v: L + (R - L) * (math.log10(v) - LOG_MIN) / (LOG_MAX - LOG_MIN)
B = T + ROW * len(DATA)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}">{s}</text>')


for e in range(LOG_MIN, LOG_MAX + 1):
    x = sx(10.0 ** e)
    out.append(f'<line x1="{x:.1f}" y1="{T - 5}" x2="{x:.1f}" y2="{B}" stroke="{INK}" '
               f'stroke-width="0.6" stroke-dasharray="2 3"/>')
    label = "1" if e == 0 else f"10<tspan dy=\"-6\" font-size=\"9\">\u2212{-e}</tspan>"
    out.append(f'<text x="{x:.1f}" y="{B + 20}" fill="{INK}" font-size="12" text-anchor="middle">{label}</text>')
for k, (name, v) in enumerate(DATA):
    y = T + ROW * k + 6
    colour = RED if v >= 1 else BLUE
    out.append(f'<rect x="{L}" y="{y}" width="{sx(v) - L:.1f}" height="{ROW - 12}" fill="{colour}" '
               f'fill-opacity="0.75"/>')
    text(L - 8, y + ROW / 2 - 2, name, INK, 12, "end")
    val = "1" if v >= 1 else f"{v / 1e-5:.3g} \u00d7 10<tspan dy=\"-5\" font-size=\"8\">\u22125</tspan>"
    text(sx(v) + 6 if v < 1 else sx(v) - 6, y + ROW / 2 - 2, val, INK if v < 1 else "#ffffff", 11,
         "start" if v < 1 else "end")
out.append(f'<line x1="{L}" y1="{T - 5}" x2="{L}" y2="{B}" stroke="{INK}" stroke-width="1.5"/>')
text((L + R) / 2, B + 48, "\u2212\u03c7 (SI volume susceptibility, log scale)", INK, 13)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
