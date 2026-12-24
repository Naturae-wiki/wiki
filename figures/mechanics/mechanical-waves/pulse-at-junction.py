"""A pulse meeting the junction of two strings under the same tension.

Left: the second string is four times heavier per unit length (Z2 = 2 Z1). Right: four times
lighter (Z2 = Z1 / 2). Heights and widths are computed from the junction conditions.
Used by content/mechanics/mechanical-waves/reflection-and-transmission-of-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/pulse-at-junction.py
"""
from math import exp, hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return (f'{it(s)}<tspan font-size="9" dy="3">{i}</tspan><tspan dy="-3">\u200b</tspan>')


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 7 * ux, y1 - 7 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * uy:.1f} {by + 3.5 * ux:.1f}'
               f'L{bx + 3.5 * uy:.1f} {by - 3.5 * ux:.1f}Z" fill="{color}"/>')


SIGMA, DIST, SCALE, AMP = 0.33, 1.7, 35, 50


def bump(x, centre, width):
    return exp(-((x - centre) / width) ** 2 / 2)


for x0, ratio, title in ((14, 2.0, "into a heavier string"), (346, 0.5, "into a lighter string")):
    # ratio = Z2 / Z1 = v1 / v2 at equal tension
    r, tau = (1 - ratio) / (1 + ratio), 2 / (1 + ratio)
    xj = x0 + 3.1 * SCALE
    w1, w2 = (1.6, 3.6) if ratio > 1 else (3.0, 1.3)
    text(x0 + 150, 18, f'{title}, {sub("Z", 2)} = {"2" if ratio > 1 else "½"}{sub("Z", 1)}', INK, "middle")
    for base, after in ((100, False), (214, True)):
        left = [i / 16 for i in range(-49, 1)]
        right = [i / 16 for i in range(0, 86)]
        yl = [(r if after else 1) * bump(x, -DIST, SIGMA) for x in left]
        yr = [tau * bump(x, DIST / ratio, SIGMA / ratio) if after else 0 for x in right]
        path(f"M{xj:.1f} {base - 62}V{base + 28}", INK, 0.8, "3 3")
        curve([(xj + SCALE * x, base - AMP * y) for x, y in zip(left, yl)], BLUE, w1)
        curve([(xj + SCALE * x, base - AMP * y) for x, y in zip(right, yr)], RED, w2)
        out.append(f'<circle cx="{xj:.1f}" cy="{base}" r="3.5" fill="{INK}"/>')
        xl = xj - SCALE * DIST
        if not after:
            text(x0, base - 58, "before")
            arrow(xl + 18, base - 30, xl + 44, base - 30)
            text(xl - 20, base - 34, "1", BLUE, "end")
        else:
            text(x0, base - 58, "after")
            ya = base + 24 if r < 0 else base - 26
            arrow(xl - 14, ya, xl - 40, ya)
            text(xl + 16, ya + 4, "−1/3" if r < 0 else "+1/3", BLUE)
            xt = xj + SCALE * DIST / ratio
            if ratio > 1:
                arrow(xt + 14, base - 26, xt + 32, base - 26)
                text(xt + 38, base - 22, "2/3", RED)
            else:
                arrow(xt + 40, base - 32, xt + 74, base - 32)
                text(xt + 44, base - 44, "4/3", RED)
text(330, 262, "thicker line: heavier string; numbers: height relative to the incident pulse", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
