"""The two halves of the equivalence proof with numbers: each forbidden device plus an ordinary
machine adds up to the other forbidden device.
Used by content/thermodynamics/second-law/equivalence-of-the-statements-of-the-second-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/equivalence-energy-ledger.py
"""
from math import hypot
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

WARM, COLD = "#f1d9d3", "#d6e2ec"


def device(x, y, name, top, bottom, work, forbidden=False):
    """One machine between the reservoirs. top, bottom, work: energy leaving (+) the machine, in J."""
    hot, cold = y - 62, y + 62
    if top:
        a, b = (y - 22, hot) if top > 0 else (hot, y - 22)
        arrow(x, a, x, b, RED)
        text(x + 9, y - 37, f"{abs(top)} J", RED, "start")
    if bottom:
        a, b = (y + 22, cold) if bottom > 0 else (cold, y + 22)
        arrow(x, a, x, b, BLUE)
        text(x + 9, y + 47, f"{abs(bottom)} J", BLUE, "start")
    if work > 0:
        arrow(x + 22, y, x + 62, y)
        text(x + 44, y - 8, f"{work} J")
    elif work < 0:
        arrow(x - 62, y, x - 22, y)
        text(x - 44, y - 8, f"{-work} J")
    dash = ' stroke-dasharray="5 3"' if forbidden else ""
    out.append(f'<circle cx="{x}" cy="{y}" r="22" fill="white" stroke="{RED if forbidden else INK}" stroke-width="1.8"{dash}/>')
    text(x, y + 4.5, name, extra=BOLD)


ROWS = ((104, "C: breaks Clausius", ("C", 600, -600, 0), "E: ordinary engine", ("E", -1000, 600, 400),
         "sum: breaks Kelvin–Planck"),
        (304, "K: breaks Kelvin–Planck", ("K", -400, 0, 400), "R: ordinary refrigerator", ("R", 1000, -600, -400),
         "sum: breaks Clausius"))
for y, t1, d1, t2, d2, t3 in ROWS:
    net = tuple(a + b for a, b in zip(d1[1:], d2[1:]))
    assert sum(d1[1:]) == sum(d2[1:]) == sum(net) == 0
    for x, title, color in ((110, t1, RED), (330, t2, INK), (550, t3, RED)):
        text(x, y - 88, title, color, extra=BOLD)
        rect(x - 88, y - 80, 176, 18, WARM)
        text(x - 80, y - 67, "hot, 500 K", anchor="start", extra=' font-size="11"')
        rect(x - 88, y + 62, 176, 18, COLD)
        text(x - 80, y + 75, "cold, 300 K", anchor="start", extra=' font-size="11"')
    device(110, y, *d1, forbidden=True)
    device(330, y, *d2)
    device(550, y, d1[0] + "+" + d2[0], *net, forbidden=True)
    text(220, y + 6, "+", extra=' font-size="20"')
    text(440, y + 6, "=", extra=' font-size="20"')
path("M20 200H640", INK, 1, ' stroke-opacity=".3"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
