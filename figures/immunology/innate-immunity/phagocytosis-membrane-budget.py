"""Membrane needed by a macrophage to swallow a bead wider than itself, drawn to scale.

Diameters: macrophage 13.8 um (mean of mouse cells in suspension) and bead 20 um, Cannon and Swanson 1992.
Areas are computed for smooth spheres and constant volume.
Used by content/immunology/innate-immunity/phagocytosis.md.
Run: python figures/immunology/innate-immunity/phagocytosis-membrane-budget.py
"""
from math import pi

from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
BOLD = ' font-weight="bold"'


def start(w, h):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for k, c in (("i", INK), ("r", RED), ("b", BLUE)):
        s.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    return s


def text(x, y, s, a="", c=INK):
    o.append(f'<text x="{x}" y="{y}" fill="{c}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, f="none", a=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def circle(x, y, r, c=INK, f="none", a=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="1.5" {a}/>')


def rect(x, y, w, h, c=INK, f="none", a=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" {a}/>')


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


CELL, BEAD, S = 13.8, 20.0, 6  # um, um, pixels per um
after = (CELL ** 3 + BEAD ** 3) ** (1 / 3)
a_cell, a_bead, a_after = (pi * d * d for d in (CELL, BEAD, after))
px = lambda d: round(d * S / 2)

o = start(690, 270)
text(120, 20, "Before", MID + BOLD)
circle(52, 120, px(CELL), BLUE, BLUE, 'fill-opacity=".25"')
circle(166, 120, px(BEAD), OCHRE, OCHRE, 'fill-opacity=".35"')
text(52, 216, "macrophage", MID)
text(52, 232, f"{CELL} µm", MID)
text(166, 216, "bead with IgG", MID)
text(166, 232, f"{BEAD:.0f} µm", MID)
path("M236 120H268", INK, 2, "none", 'marker-end="url(#i)"')
text(342, 20, "After", MID + BOLD)
circle(342, 120, px(after), BLUE, BLUE, 'fill-opacity=".25"')
circle(342, 120, px(BEAD), OCHRE, "white")
circle(342, 120, px(BEAD), OCHRE, OCHRE, 'fill-opacity=".35"')
text(342, 216, "same total volume", MID)
text(342, 232, f"{after:.0f} µm", MID)
text(430, 20, "Area of smooth spheres (µm²)", BOLD)
K = 0.088
for y, s, parts in ((48, "cell before", ((a_cell, BLUE),)),
                    (112, "around the bead", ((a_bead, OCHRE),)),
                    (176, "around the bead + cell surface after", ((a_bead, OCHRE), (a_after, BLUE)))):
    text(430, y, s)
    x = 430
    for a, c in parts:
        rect(x, y + 7, round(a * K), 22, c, c, 'fill-opacity=".4"')
        text(x + round(a * K) // 2, y + 23, f"{a:.0f}", MID)
        x += round(a * K)
tot = a_bead + a_after
text(430, 226, f"total about {round(tot, -1):.0f}, {tot / a_cell:.1f} times")
text(430, 242, "the cell before: folds and inner")
text(430, 258, "stores must supply the rest")
save()
