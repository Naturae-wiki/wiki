"""Mean-field theory of ordering. Left: spontaneous (or sublattice) magnetization for S = 1/2 and
S = 7/2. Right: inverse susceptibility of a paramagnet, a ferromagnet and a two-sublattice
antiferromagnet (S = 5/2, neighbours on the other sublattice only), with the branches below the
Neel temperature.
Used by content/condensed-matter-physics/magnetism/ferromagnetism-and-antiferromagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/ordering-and-inverse-susceptibility.py
"""
import re
from math import tanh, sinh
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


def brillouin(x, s):
    a, b = (2 * s + 1) / (2 * s), 1 / (2 * s)
    return a / tanh(a * x) - b / tanh(b * x)


def order(t, s):
    """Reduced magnetization m = B_S(3 S m / ((S + 1) t)) by bisection; t = T / T_ordering."""
    if t >= 1:
        return 0.0
    lo, hi = 1e-4, 1.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if brillouin(3 * s * m / ((s + 1) * t), s) > m else (lo, m)
    return lo


def inv_parallel(t, s):
    """T_N-scaled inverse susceptibility (units T_N / C) along the sublattice axis below T_N."""
    x = 3 * s * order(t, s) / ((s + 1) * t)
    a, b = (2 * s + 1) / (2 * s), 1 / (2 * s)
    slope = b * b / sinh(b * x) ** 2 - a * a / sinh(a * x) ** 2   # derivative of the Brillouin function
    return t * (s + 1) / (3 * s * slope) + 1


def px(t):
    return 55 + t / 1.2 * 250


def py(m):
    return Y0 - m / 1.05 * (Y0 - Y1)


ts = [0.04 + 0.03 * i for i in range(29)] + [0.9, 0.92, 0.94, 0.96, 0.98, 0.99, 0.996, 1.0]
out = [f'<path d="M55 {Y1}V{Y0}H310" fill="none" stroke="{INK}"/>']
for t in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4M55 {py(t):.1f}h-4" stroke="{INK}"/>' + text(px(t), Y0 + 17, f"{t:g}", "middle") + text(48, py(t) + 4, f"{t:g}", "end"))
out.append(line([(px(0), py(1))] + [(px(t), py(order(t, 0.5))) for t in ts], RED))
out.append(line([(px(0), py(1))] + [(px(t), py(order(t, 3.5))) for t in ts], BLUE, 2, "7 4"))
out.append(line([(70, 196), (98, 196)], RED) + text(104, 200, f"{it('S')} = 1/2"))
out.append(line([(70, 214), (98, 214)], BLUE, 2, "7 4") + text(104, 218, f"{it('S')} = 7/2"))
out.append(text(182, Y0 + 38, f"{it('T')} / {it('T')}{sub('c')}  or  {it('T')} / {it('T')}{sub('N')}", "middle"))
out.append(vtext(16, 141, f"order parameter {it('m')}"))


def qx(t):
    return 460 + t / 2.6 * 190


def qy(v):
    return Y0 - v / 4 * (Y0 - Y1)


out.append(f'<path d="M385 {Y0}H652M460 {Y1}V{Y0}" fill="none" stroke="{INK}"/>')
for t in (-1, 0, 1, 2):
    out.append(f'<path d="M{qx(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(qx(t), Y0 + 17, f"{t}".replace("-", "−"), "middle"))
for v in (1, 2, 3, 4):
    out.append(f'<path d="M460 {qy(v):.1f}h-4" stroke="{INK}"/>' + text(453, qy(v) + 4, v, "end"))
out.append(line([(qx(0), qy(0)), (qx(2.6), qy(2.6))], INK, 1.5, "2 3"))
out.append(line([(qx(1), qy(0)), (qx(2.6), qy(1.6))], RED))
out.append(line([(qx(-1), qy(0)), (qx(1), qy(2))], BLUE, 1, "2 4"))
out.append(line([(qx(0), qy(2)), (qx(1), qy(2)), (qx(2.6), qy(3.6))], BLUE, 2, "7 4"))
par = [(t, inv_parallel(t, 2.5)) for t in [0.4 + 0.02 * i for i in range(30)] + [0.999]]
out.append(line([(qx(t), qy(v)) for t, v in par if v <= 4] + [(qx(1), qy(2))], GREEN, 2, "9 3 2 3"))
out.append(text(516, 44, f"{it('χ')}{sub('∥')}") + text(476, qy(2) - 6, f"{it('χ')}{sub('⊥')}"))
out.append(text(600, 62, "antiferro", "middle") + text(626, qy(2.62), "Curie", "end") + text(652, qy(0.62), "ferro", "end"))
out.append(text(400, qy(0) - 40, f"{it('θ')} = −{it('T')}{sub('N')}", "middle"))
out.append(text(520, Y0 + 38, f"{it('T')} / ordering temperature", "middle"))
out.append(vtext(362, 141, f"1/{it('χ')}, in units of {it('T')}{sub('order')}/{it('C')}"))
save(out, 660, 300)
