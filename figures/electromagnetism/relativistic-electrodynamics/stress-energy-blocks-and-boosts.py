"""The electromagnetic stress-energy tensor: what its sixteen entries mean, and how T^00 changes.

Left: the array T^(mu nu), with energy density, energy flux / c, c times momentum density and the
stresses. Right: energy density found by an observer moving at speed beta c along x, for a static
electric field across the motion, one along it, and a light wave travelling along x, each from
T'^00 = gamma^2 (T^00 - 2 beta T^01 + beta^2 T^11).
Used by content/electromagnetism/relativistic-electrodynamics/electromagnetic-stress-energy-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/relativistic-electrodynamics/stress-energy-blocks-and-boosts.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


GX, GY, S = 62, 62, 52                  # left panel: corner of the array and cell size


def boosted(beta, t00, t01, t11):
    return (t00 - 2 * beta * t01 + beta * beta * t11) / (1 - beta * beta)


def entry(x, y, main, index, tail=""):
    """Symbol with a subscript, centred at x."""
    w = 8.5 * len(main) + 6 * len(index) + 8 * len(tail)
    text(x - w / 2, y, main, "start")
    text(x - w / 2 + 8.5 * len(main) + 1, y + 4, index, "start", size=10)
    if tail:
        text(x - w / 2 + 8.5 * len(main) + 7 * len(index), y, tail, "start")


def cell(row, col, color, opacity):
    out.append(f'<rect x="{GX + col * S}" y="{GY + row * S}" width="{S}" height="{S}" fill="{color}" '
               f'fill-opacity="{opacity}" stroke="{INK}" stroke-width="1"/>')


AX = "xyz"
for r in range(4):
    for col in range(4):
        x, y = GX + (col + 0.5) * S, GY + (r + 0.5) * S + 5
        if r == col == 0:
            cell(r, col, RED, 0.3)
            text(x, y, "u", size=15)
        elif r == 0:
            cell(r, col, BLUE, 0.2)
            entry(x, y, "S", AX[col - 1], "/c")
        elif col == 0:
            cell(r, col, GREEN, 0.2)
            entry(x, y, "cg", AX[r - 1])
        else:
            cell(r, col, INK, 0.12 if r == col else 0.03)
            entry(x, y, "−σ", AX[r - 1] + AX[col - 1])
for k in range(4):
    text(GX + (k + 0.5) * S, GY - 8, str(k))
    text(GX - 12, GY + (k + 0.5) * S + 5, str(k))
text(GX + 2 * S, GY - 30, "column ν: direction of flow")
out.append(f'<text transform="translate(24 {GY + 2 * S}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">row μ: what flows</text>')
text(GX + 2 * S, GY + 4 * S + 24, "row 0: energy; rows 1, 2, 3: momentum")
text(GX + 2 * S, GY + 4 * S + 43, "darker diagonal: pressures")

# --- Right: energy density against the observer's speed ---
X0, X1, Y0, Y1, BM, UM = 372, 600, 270, 30, 0.8, 4.8


def px(b):
    return X0 + b / BM * (X1 - X0)


def py(v):
    return Y0 - v / UM * (Y0 - Y1)


line([(X0, Y1 - 8), (X0, Y0), (X1 + 5, Y0)], INK, 1)
for b in (0, 0.2, 0.4, 0.6, 0.8):
    line([(px(b), Y0), (px(b), Y0 + 5)], INK, 1)
    text(px(b), Y0 + 20, f"{b:g}")
for v in range(5):
    line([(X0 - 5, py(v)), (X0, py(v))], INK, 1)
    text(X0 - 9, py(v) + 5, str(v), "end")
CASES = ((0, 1, RED, "", "E across the motion", 0.13, 2.5), (0, -1, BLUE, "8 4", "E along the motion", 0.38, 0.72),
         (1, 1, GREEN, "2 3", "light, followed", 0.03, 0.2))
for t01, t11, color, dash, label, lb, lv in CASES:
    line([(px(BM * i / 60), py(boosted(BM * i / 60, 1, t01, t11))) for i in range(61)], color, 2.4, dash)
    text(px(lb), py(lv), label, "start", color)
text((X0 + X1) / 2, Y0 + 42, "speed of the observer, v / c")
out.append(f'<text transform="translate(338 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">energy density / u</text>')

if __name__ == "__main__":
    for case in CASES:
        print(case[4], boosted(0.6, 1, *case[:2]))
    save(630, 322)
