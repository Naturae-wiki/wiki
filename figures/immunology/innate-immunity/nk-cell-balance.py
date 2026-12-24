"""Natural killer cell: a balance of signals.

Four target cells with assumed activating and inhibitory scores; the script adds them and draws the outcome.
Used by content/immunology/innate-immunity/natural-killer-cells.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/nk-cell-balance.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 458
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def ends(d):
    """Heights where a vertical line d pixels off centre meets the NK cell and the target."""
    return round(52 + sqrt(34 ** 2 - d ** 2)), round(170 - sqrt(38 ** 2 - d ** 2))


UNIT = 10  # pixels per unit of signal
# name (two lines), activating score, inhibitory score, class I drawn, activating ligands drawn
CASES = (("healthy cell", "", 2, 5, 3, 1),
         ("class I lost", "(some viruses)", 2, 0, 0, 1),
         ("stressed cell", "(some tumours)", 8, 5, 3, 4),
         ("red blood cell", "", 0, 0, 0, 0))

for i, (n1, n2, act, inh, mhc, lig) in enumerate(CASES):
    cx = 88 + 168 * i
    # NK cell above, target below
    circle(cx, 52, 34, LBLUE, BLUE, 2)
    text(cx, 56, "NK cell", "middle")
    circle(cx, 170, 38, LOCHRE if act or inh else LRED, INK, 2)
    text(cx, 174, "target", "middle")
    text(cx, 226, n1, "middle")
    if n2:
        text(cx, 241, n2, "middle")
    # class I with inhibitory receptors on the left, ligands with activating receptors on the right
    for k in range(mhc):
        x = cx - 10 - 9 * k
        top, low = ends(10 + 9 * k)
        path(f"M{x} {top}V102", BLUE, 2.5)
        path(f"M{x - 3} 104h6", BLUE, 3)
        path(f"M{x} {low}V110", INK, 2.5)
        rect(x - 3, 108, 6, 6, "white", INK, 1.2)
    for k in range(lig):
        x = cx + 9 + 8 * k
        top, low = ends(9 + 8 * k)
        path(f"M{x} {top}V102", RED, 2.5)
        path(f"M{x} {low}V110", RED, 2.5)
        path(f"M{x - 3} 112l3 -6l3 6z", RED, 1, RED)
    # bars: activation up, inhibition down, from a zero line
    z = 346
    path(f"M{cx - 60} {z}h120", INK, 1.2)
    if act:
        rect(cx - 34, z - UNIT * act, 24, UNIT * act, LRED, RED, 1.8)
    text(cx - 22, z - UNIT * act - 5, f"+{act}" if act else "0", "middle", RED)
    if inh:
        rect(cx + 10, z, 24, UNIT * inh, LBLUE, BLUE, 1.8)
    text(cx + 22, z + UNIT * inh + 15, f"−{inh}" if inh else "0", "middle", BLUE)
    net = act - inh
    s = f"+{net}" if net > 0 else (f"−{-net}" if net < 0 else "0")
    text(cx, 426, f"net {s}: " + ("kill" if net > 0 else "spare"), "middle", INK, ' font-weight="bold"')

text(8, 450, "Bars: red up, activating signals; blue down, inhibitory signals. The scores are assumed, for illustration.")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
