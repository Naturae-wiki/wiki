"""A ladder of reversible engines, each doing the same work, marks equal steps of temperature.

Each engine absorbs the heat rejected by the one above. Band widths are proportional to heat.
Used by content/thermodynamics/second-law/thermodynamic-temperature-scale.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/kelvin-scale-engine-ladder.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 375
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


STEP = 100                  # work of each engine (J) and temperature step (K)
TOP, DY, XC = 30, 52, 250   # pixel row of 600 K, pixels per step, centre of the band
PX = 0.42                   # pixels per joule


def row(t):
    return TOP + (600 - t) / 100 * DY


path(f"M92 {TOP - 8}V{row(0):.0f}")
for t in range(600, -1, -100):
    y = row(t)
    path(f"M92 {y}h-5")
    text(82, y + 4, str(t), INK, "end")
for t in range(600, 0, -100):
    y, w = row(t), t * PX          # heat t joules at temperature t kelvins
    w2 = (t - STEP) * PX
    out.append(f'<rect x="{XC - w / 2:.1f}" y="{y - 9}" width="{w:.1f}" height="18" fill="#f0dcd3" stroke="{RED}"/>')
    text(XC, y + 4.5, f"{t} J" if t > 100 else "100", RED)
    if t > STEP:
        path(f"M{XC - w2 / 2:.1f} {y + 9}V{y + DY - 9}M{XC + w2 / 2:.1f} {y + 9}V{y + DY - 9}", RED, 1, "3 3")
        out.append(f'<circle cx="{XC}" cy="{y + DY / 2}" r="11" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        text(XC, y + DY / 2 + 4, "R", extra=' font-size="11"')
        arrow(XC + 13, y + DY / 2, 424, y + DY / 2, BLUE, 2)
        text(431, y + DY / 2 + 4, f"work {STEP} J", BLUE, "start")
path(f"M97 {row(0)}H424", INK, 1.2, "6 4")
text(431, row(0) + 4, "no heat left: absolute zero", INK, "start")
text(431, TOP + 4, "heat taken from the source", RED, "start")
text(0, 0, "thermodynamic temperature (K)", extra=f' transform="translate(30 {(row(0) + TOP) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
