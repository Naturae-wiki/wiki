"""Energy flow, to scale, in two engines in series (a combined-cycle plant), per 100 J of fuel heat.
Used by content/thermodynamics/second-law/heat-engines.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/combined-cycle-energy-flow.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


ETA1, ETA2 = 0.40, 0.35          # efficiencies of the gas turbine and of the steam cycle
Q = 100.0
W1 = ETA1 * Q
Q1 = Q - W1                      # rejected by the first engine, taken in by the second
W2 = ETA2 * Q1
Q2 = Q1 - W2
S = 1.5                          # pixels per joule: band widths are to scale
TOP = 70


def band(x1, y1, x2, y2, h, color):
    """Horizontal band of height h from (x1, y1) to (x2, y2), upper edges given."""
    m = (x1 + x2) / 2
    out.append(f'<path d="M{x1} {y1:.1f}C{m} {y1:.1f} {m} {y2:.1f} {x2} {y2:.1f}v{h:.1f}'
               f'C{m} {y2 + h:.1f} {m} {y1 + h:.1f} {x1} {y1 + h:.1f}Z" fill="{color}" fill-opacity=".35" '
               f'stroke="{color}"/>')


def engine(x, y, h, line1, line2):
    out.append(f'<rect x="{x}" y="{y:.1f}" width="100" height="{h:.1f}" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    text(x + 50, y + h / 2 - 4, line1)
    text(x + 50, y + h / 2 + 13, line2)


y1 = TOP + W1 * S                # upper edge of the heat leaving engine 1
y2 = y1 + W2 * S + 24            # upper edge of the final waste heat
band(20, TOP, 130, TOP, Q * S, RED)
band(230, TOP, 520, TOP - 40, W1 * S, GREEN)
band(230, y1, 340, y1 + 24, Q1 * S, OCHRE)
band(440, y1 + 24, 520, y1 + 4, W2 * S, GREEN)
band(440, y2, 520, y2 + 14, Q2 * S, BLUE)
engine(130, TOP, Q * S, "gas turbine", f"η = {ETA1:.2f}")
engine(340, y1 + 24, Q1 * S, "steam cycle", f"η = {ETA2:.2f}")
text(75, TOP + 72, "fuel heat")
text(75, TOP + 89, f"{Q:.0f} J")
text(285, y1 + 58, "hot exhaust")
text(285, y1 + 75, f"{Q1:.0f} J")
text(530, TOP - 40 + W1 * S / 2 + 5, f"work {W1:.0f} J", GREEN, "start")
text(530, y1 + 4 + W2 * S / 2 + 5, f"work {W2:.0f} J", GREEN, "start")
text(530, y2 + 14 + Q2 * S / 2 - 3, "waste heat", BLUE, "start")
text(530, y2 + 14 + Q2 * S / 2 + 14, f"{Q2:.0f} J", BLUE, "start")
text(20, 270, f"total work {W1 + W2:.0f} J:", INK, "start")
text(20, 288, f"overall η = {(W1 + W2) / Q:.2f}", INK, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
