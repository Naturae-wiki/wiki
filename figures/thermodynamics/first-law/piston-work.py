"""A gas pushing a piston of area A outwards by dx: the swept volume is dV = A dx and the work p dV.

Used by content/thermodynamics/first-law/thermodynamic-work.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/piston-work.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 220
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


T, B, L, P, D = 50, 160, 70, 330, 56   # cylinder top, bottom, closed end, piston face, dx in pixels
out.append(f'<rect x="{L}" y="{T}" width="{P - L}" height="{B - T}" fill="{BLUE}" fill-opacity="0.16"/>')
hatch = "".join(f"M{P + 18 + k} {B}L{P + 18 + k + 8} {T}" for k in range(4, D - 8, 11))
path(hatch, OCHRE, 1)
path(f"M540 {T}H{L}V{B}H540", INK, 3)
out.append(f'<rect x="{P}" y="{T + 2}" width="18" height="{B - T - 4}" fill="{INK}" fill-opacity="0.55" stroke="{INK}"/>')
out.append(f'<rect x="{P + D}" y="{T + 2}" width="18" height="{B - T - 4}" fill="none" stroke="{INK}" stroke-dasharray="5 4"/>')
arrow(P - 90, 105, P - 3, 105, RED, 2.5)
text(P - 50, 92, f"force {it('pA')}", "middle", RED)
text(L + 78, 90, f"gas at pressure {it('p')}", "middle")
text(L + 78, 135, f"volume {it('V')}", "middle")
arrow(520, 105, P + D + 22, 105, GREEN, 2.5)
text(528, 100, f"force {it('p')}<tspan font-size=\"11\" dy=\"3\">ext</tspan><tspan dy=\"-3\" font-style=\"italic\">A</tspan>", color=GREEN)
text(528, 118, "from outside", color=GREEN)
path(f"M{P} {B + 6}v16M{P + D} {B + 6}v16", INK, 1)
arrow(P, B + 16, P + D, B + 16)
text(P + D / 2, B + 36, f"d{it('x')}", "middle")
path(f"M{P + 46} {T - 22}V{T + 8}", OCHRE, 1)
text(P + 46, T - 28, f"swept volume d{it('V')} = {it('A')} d{it('x')}", "middle", OCHRE)
text(L, T - 10, f"cylinder, cross-section {it('A')}")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
