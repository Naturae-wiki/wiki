"""Top: a sharp reversal, the only one possible for Ising spins, and a reversal of classical vector
spins spread evenly over n = 10 bonds. Bottom: energy of the two walls in a chain against n.
Used by content/condensed-matter-physics/magnetism/heisenberg-and-ising-models.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/domain-wall-cost.py
"""
import re
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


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


N = 10


def arrow(x, y, angle, color):
    """Arrow of length 26 centred at (x, y); angle 0 points up."""
    ux, uy = sin(angle), -cos(angle)
    x1, y1, x2, y2 = x - 13 * ux, y - 13 * uy, x + 13 * ux, y + 13 * uy
    bx, by = x2 - 7 * ux, y2 - 7 * uy
    return (f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x2:.1f} {y2:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')


out = [text(12, 38, "Ising: sharp"), text(12, 54, "wall, one bond"), text(12, 98, "vector spins:"), text(12, 114, f"twist over {N} bonds")]
for i in range(15):
    x = 160 + i * 34
    out.append(arrow(x, 42, 0 if i < 7 else pi, RED))
    out.append(arrow(x, 102, pi * min(max(i - 2, 0), N) / N, BLUE))
out.append(line([(160 + 6.5 * 34, 22), (160 + 6.5 * 34, 64)], INK, 1, "3 3"))
Y0, Y1 = 312, 150


def px(n):
    return 160 + (n - 1) / 19 * 440


def py(e):
    return Y0 - e / 2.3 * (Y0 - Y1)


out.append(f'<path d="M145 {Y1}V{Y0}H610" fill="none" stroke="{INK}"/>')
for e in (0, 0.5, 1, 1.5, 2):
    out.append(f'<path d="M145 {py(e):.1f}h-4" stroke="{INK}"/>' + text(138, py(e) + 4, f"{e:g}", "end"))
for n in (1, 5, 10, 15, 20):
    out.append(f'<path d="M{px(n):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(n), Y0 + 17, n, "middle"))
out.append(line([(px(1), py(2)), (px(20), py(2))], RED))
out.append(line([(px(n), py(n * (1 - cos(pi / n)))) for n in range(1, 21)], BLUE, 1.5, "6 4"))
for n in range(1, 21):
    out.append(f'<circle cx="{px(n):.1f}" cy="{py(n * (1 - cos(pi / n))):.1f}" r="3.2" fill="{BLUE}"/>')
out.append(text(380, py(2) - 7, f"Ising wall: 2{it('JS')}² at any size", "middle"))
out.append(text(350, 236, f"twisted wall: {it('n JS')}²(1 − cos(π/{it('n')}))"))
out.append(text(378, Y0 + 38, f"number of bonds {it('n')} over which the spins turn", "middle"))
out.append(vtext(98, 231, f"wall energy / {it('JS')}²"))
save(out, 660, 358)
