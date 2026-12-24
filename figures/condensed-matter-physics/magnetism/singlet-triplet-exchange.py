"""Left: probability density of the separation of two electrons in the two lowest orbitals of a box of
length L, for the symmetric (singlet) and antisymmetric (triplet) orbital state. Right: energy of the
singlet relative to the triplet for two sites with hopping t, on-site repulsion U and exchange
integral K = 0.01 U.
Used by content/condensed-matter-physics/magnetism/exchange-interaction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/singlet-triplet-exchange.py
"""
import re
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that returns to the baseline afterwards (a zero-width space carries the shift)."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Estimated width in pixels of a label, markup removed."""
    plain = re.sub(r"<[^>]*>|\u200b", "", s).replace("&gt;", ">").replace("&lt;", "<")
    return 6.9 * len(plain)


def text(x, y, s, anchor="start", color=INK, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    if "<tspan" in str(s) and anchor != "start":   # some renderers misplace anchored text with tspans
        x, anchor = x - width(s) / (2 if anchor == "middle" else 1), "start"
    left = x - {"start": 0, "middle": box / 2, "end": box}[anchor]
    back = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>' if box else ""
    return back + f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y + width(s) / 2:.1f}) rotate(-90)">{s}</text>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


Y0, Y1 = 250, 32


def density(s, sign, n=200):
    """Probability density of x2 - x1 = s (in units of L), by the midpoint rule."""
    h = (1 - abs(s)) / n
    tot = 0
    for i in range(n):
        x = max(0, -s) + (i + 0.5) * h
        y = x + s
        psi = sqrt(2) * (sin(pi * x) * sin(2 * pi * y) + sign * sin(2 * pi * x) * sin(pi * y))
        tot += psi * psi * h
    return tot


def px(s):
    return 190 + s * 135


def py(p):
    return Y0 - p / 2.4 * (Y0 - Y1)


grid = [i / 40 - 1 for i in range(81)]
out = [f'<path d="M55 {Y1}V{Y0}H325" fill="none" stroke="{INK}"/>']
for s in (-1, -0.5, 0, 0.5, 1):
    out.append(f'<path d="M{px(s):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(s), Y0 + 17, f"{s:g}".replace("-", "−"), "middle"))
for p in (0, 1, 2):
    out.append(f'<path d="M55 {py(p):.1f}h-4" stroke="{INK}"/>' + text(48, py(p) + 4, p, "end"))
out.append(line([(px(s), py(density(s, 1))) for s in grid], BLUE, 2, "7 4"))
out.append(line([(px(s), py(density(s, -1))) for s in grid], RED))
out.append(text(190, Y0 + 38, f"separation ({it('x')}{sub('2')} − {it('x')}{sub('1')}) / {it('L')}", "middle"))
out.append(vtext(20, 141, "probability density"))
out.append(line([(62, 14), (90, 14)], BLUE, 2, "7 4") + text(96, 18, "singlet"))
out.append(line([(190, 14), (218, 14)], RED) + text(224, 18, "triplet"))


K = 0.01


def singlet(t):
    """Lowest eigenvalue of the singlet matrix, in units of U, with the triplet at zero."""
    return (1 + 2 * K - sqrt((1 - 2 * K) ** 2 + 16 * t * t)) / 2


def qx(t):
    return 410 + t / 0.12 * 235


def qy(e):
    return Y0 - (e + 0.04) / 0.07 * (Y0 - Y1)


tc = sqrt(K / 2)
out.append(f'<path d="M410 {Y1}V{Y0}H650" fill="none" stroke="{INK}"/>')
for e in range(-4, 4):
    out.append(f'<path d="M410 {qy(e / 100):.1f}h-4" stroke="{INK}"/>' + text(403, qy(e / 100) + 4, f"{e / 100:g}".replace("-", "−"), "end"))
for t in (0, 0.04, 0.08, 0.12):
    out.append(f'<path d="M{qx(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(qx(t), Y0 + 17, f"{t:g}", "middle"))
out.append(line([(qx(tc), qy(0)), (qx(tc), Y0)], INK, 1, "2 3"))
out.append(line([(qx(0), qy(0)), (qx(0.12), qy(0))], RED))
out.append(line([(qx(i / 250), qy(singlet(i / 250))) for i in range(31)], BLUE, 2, "7 4"))
out.append(text(530, Y0 + 38, f"hopping {it('t')} / {it('U')}", "middle"))
out.append(vtext(362, 141, f"energy / {it('U')}, from the triplet"))
out.append(text(480, qy(0.0185) - 8, "singlet"))
out.append(text(612, qy(0) - 7, "triplet", "middle"))
out.append(text(qx(tc) - 6, 205, f"{it('J')} &gt; 0", "end") + text(qx(tc) - 6, 221, "parallel", "end"))
out.append(text(qx(tc) + 6, 224, f"{it('J')} &lt; 0") + text(qx(tc) + 6, 240, "antiparallel"))
save(out, 660, 300)
