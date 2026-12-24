"""Reversible isothermal expansion of one mole of ideal gas at 300 K.

Left: the isotherm with the areas under three successive doublings of the volume; each is RT ln 2.
Right: the energy balance, in which the heat drawn from the bath leaves again as work.
Used by content/thermodynamics/first-law/isothermal-process.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/isothermal-doublings.py
"""
from math import atan2, cos, log, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", fill="none", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def head(x, y, dx, dy, color=INK, size=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    a = atan2(dy, dx)
    pts = " ".join(f"{x - size * cos(a + s):.1f},{y - size * sin(a + s):.1f}" for s in (-0.42, 0.42))
    out.append(f'<polygon points="{x:.1f},{y:.1f} {pts}" fill="{color}"/>')


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')


def hatch(name, color, angle):
    """Define a hatching pattern, used as fill="url(#name)"."""
    out.append(f'<pattern id="{name}" width="6" height="6" patternUnits="userSpaceOnUse" '
               f'patternTransform="rotate({angle})"><rect width="6" height="6" fill="#fff"/>'
               f'<path d="M0 0V6" stroke="{color}" stroke-width="2"/></pattern>')


def axes(x0, x1, y0, y1, xticks, yticks):
    """Axes with the corner at (x0, y0); ticks are (pixel, label) pairs."""
    path(f"M{x0} {y1}V{y0}H{x1}" + "".join(f"M{x:.1f} {y0}v4" for x, _ in xticks)
         + "".join(f"M{x0} {y:.1f}h-4" for y in (t[0] for t in yticks)))
    for x, s in xticks:
        text(x, y0 + 17, s, "middle")
    for y, s in yticks:
        text(x0 - 8, y + 4, s, "end")


BOLD = ' font-weight="bold"'
RT = 8.314 * 300
L, R, T, B = 52, 372, 40, 255


def px(v):
    return L + v / 45 * (R - L)


def py(p):
    return B - p / 5.6 * (B - T)


def iso(a, b, n):
    vs = [a * (b / a) ** (i / n) for i in range(n + 1)]
    return [(px(v), py(RT / v / 100)) for v in vs]


hatch("h1", RED, 45)
hatch("h2", BLUE, -45)
hatch("h3", GREEN, 0)
text((L + R) / 2, 18, "Each doubling gives the same work", "middle", extra=BOLD)
for (a, b), fill in zip(((5, 10), (10, 20), (20, 40)), ("h1", "h2", "h3")):
    pts = iso(a, b, 12)
    d = f"M{px(a):.1f} {B}L" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f"V{B}z"
    path(d, INK, 1, fill=f"url(#{fill})", extra=' fill-opacity="0.55"')
curve(iso(RT / 540, 45, 36), INK, 2.2)
axes(L, R, B, T, [(px(v), v) for v in (0, 5, 10, 20, 40)], [(py(p), p) for p in range(6)])
text((L + R) / 2, B + 36, f'volume {it("V")} (L)', "middle")
vtext(18, (T + B) / 2, f'pressure {it("p")} (bar)')
W2 = f"{RT * log(2):.0f} J"
for v, y, x_end, y_end in ((11.5, 92, 7.4, 2.4), (18.5, 134, 14, 1.1), (30, 176, 28, 0.55)):
    text(px(v) + 3, y + 4, W2)
    path(f"M{px(v):.1f} {y}L{px(x_end):.1f} {py(y_end):.1f}", INK, 1)
    dot(px(x_end), py(y_end))
text(px(9.4), py(5.1), f'{it("pV")} = const, 300 K')

# Right: energy flow.
text(530, 18, "Where the energy goes", "middle", extra=BOLD)
path("M440 215h180v40h-180z", RED, 1, fill="#ecd9d5")
text(530, 240, "bath at 300 K", "middle")
path("M470 85V205H590V85", INK, 2)
path("M471 120H589V204H471z", "none", 0, fill="#d3dce2")
path("M471 110h118v10h-118z", INK, 1, fill="#b9b2a6")
text(530, 145, "gas", "middle")
text(530, 163, f'Δ{it("U")} = 0', "middle")
path("M530 219V185", RED, 5)
head(530, 174, 0, -1, RED, 15)
text(543, 193, f'{it("Q")}', color=RED, extra=BOLD)
path("M530 108V67", BLUE, 5)
head(530, 55, 0, -1, BLUE, 15)
text(543, 72, f'{it("W")} = {it("Q")}', color=BLUE, extra=BOLD)
text(530, B + 20, f'per doubling: {it("Q")} = {it("W")} = {it("RT")} ln 2', "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
