"""Compressing one mole of ideal gas at 300 K from 1 to 2 bar with N equal weights on the piston.

Left: the external pressure for N = 1 and N = 4 steps, above the isotherm. Right: work done on the
gas to compress it, and work recovered when the weights are taken off again, against N. The gap is
RT/2N; both tend to RT ln 2.
Used by content/thermodynamics/first-law/quasi-static-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/work-in-steps.py
"""
from math import atan2, cos, log, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    a = atan2(y1 - y0, x1 - x0)
    head = "".join(f"M{x1:.1f} {y1:.1f}L{x1 - 7 * cos(a + s):.1f} {y1 - 7 * sin(a + s):.1f}" for s in (-0.45, 0.45))
    path(f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}{head}", color, width)


RT = 8.314 * 300           # J, for one mole
L, R, T, B = 56, 300, 40, 250


def vol(p):
    """Volume in litres at p bar."""
    return RT / (p * 1e5) * 1e3


def px(v):
    return L + (v - 10) / 17 * (R - L)


def py(p):
    return B - p / 2.3 * (B - T)


path(f"M{L} {T}V{B}H{R}" + "".join(f"M{px(v):.1f} {B}v4" for v in (10, 15, 20, 25))
     + "".join(f"M{L} {py(p):.1f}h-4" for p in (0, 1, 2)))


def stairs(n):
    """External pressure while the n weights are added one at a time."""
    pts = [(px(vol(1)), py(1))]
    for i in range(1, n + 1):
        pts += [(px(vol(1 + (i - 1) / n)), py(1 + i / n)), (px(vol(1 + i / n)), py(1 + i / n))]
    return pts


curve(stairs(1), RED, 1.8, "7 4")
curve(stairs(4), BLUE, 1.8)
curve([(px(vol(1 + i / 20)), py(1 + i / 20)) for i in range(21)], INK, 2.2)
for p in (1, 2):
    out.append(f'<circle cx="{px(vol(p)):.1f}" cy="{py(p):.1f}" r="4.5"/>')
for v in (10, 15, 20, 25):
    text(px(v), B + 17, v, "middle")
for p in (0, 1, 2):
    text(L - 7, py(p) + 4, p, "end")
text((L + R) / 2, B + 36, f"volume {it('V')} (L)", "middle")
vtext(22, (T + B) // 2, "external pressure (bar)")
text(px(18.5), py(2) - 8, "one weight", "middle", RED)
text(px(18.4), py(1.6), "four weights", color=BLUE)
text(px(17.6), py(1.12), "isotherm", "end")

# --- Right: work against N ---
L2, R2 = 380, 610
NS = (1, 2, 4, 8, 16, 32)


def qx(n):
    return L2 + 14 + log(n, 2) / 5 * (R2 - L2 - 28)


def qy(w):
    return B - (w - 1.0) / 1.7 * (B - T)


path(f"M{L2} {T}V{B}H{R2}" + "".join(f"M{qx(n):.1f} {B}v4" for n in NS)
     + "".join(f"M{L2} {qy(w):.1f}h-4" for w in (1, 1.5, 2, 2.5)))
lim = RT * log(2) / 1e3
path(f"M{L2} {qy(lim):.1f}H{R2}", INK, 1.2, "3 3")
w_in = [(qx(n), qy(RT / 1e3 * sum(1 / (n + i - 1) for i in range(1, n + 1)))) for n in NS]
w_out = [(qx(n), qy(RT / 1e3 * sum(1 / (n + i) for i in range(1, n + 1)))) for n in NS]
curve(w_in, RED, 1.5)
curve(w_out, GREEN, 1.5, "7 4")
for x, y in w_in:
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
for x, y in w_out:
    out.append(f'<rect x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6" fill="{GREEN}"/>')
for n in NS:
    text(qx(n), B + 17, n, "middle")
for w in (1, 1.5, 2, 2.5):
    text(L2 - 7, qy(w) + 4, f"{w:.1f}", "end")
text((L2 + R2) / 2, B + 36, f"number of weights {it('N')}", "middle")
vtext(344, (T + B) // 2, "work (kJ)")
text(qx(2) + 10, qy(2.12), "spent on compression", color=RED)
text(qx(2) + 12, qy(1.36), "recovered on expansion", color=GREEN)
text(R2 + 4, qy(lim) + 4, f"{it('RT')} ln 2")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
