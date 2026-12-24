"""Spatial coherence: an extended source blurs the fringes of a double slit.

Left, top: a source of width w at distance D from slits a distance d apart (not to scale); its two
edge points reach the slits with different path differences. Left, bottom: the computed fringes
for w d / (lambda D) = 0, 0.5 and 1. Right: visibility of the fringes against the slit
separation in units of lambda / theta_s, for a uniform strip, |sin(pi u) / (pi u)|, and for a
uniform disc, |2 J1(pi u) / (pi u)|, with J1 from its integral representation.
Used by content/optics/coherence/spatial-coherence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/coherence/source-size-and-visibility.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def strip(u):
    """Signed degree of coherence for a uniform strip."""
    return 1.0 if u == 0 else sin(pi * u) / (pi * u)


def disc(u, n=200):
    """The same for a uniform disc: 2 J1(z) / z with J1(z) = (1/pi) int cos(t - z sin t) dt."""
    if u == 0:
        return 1.0
    z = pi * u
    j1 = sum(cos(t - z * sin(t)) for t in (pi * (i + 0.5) / n for i in range(n))) / n
    return 2 * j1 / z


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left, top: geometry ---
XS, XP, YC = 50, 262, 78                       # source, slit plane, axis
WS, DS = 60, 56                                # drawn source width and slit separation
out.append(f'<path d="M{XS} {YC}H{XP}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{XS} {YC - WS / 2}v{WS}" stroke="{INK}" stroke-width="7"/>')
a, b = YC - DS / 2, YC + DS / 2
out.append(f'<path d="M{XP} {YC - 62}V{a - 4}M{XP} {a + 4}V{b - 4}M{XP} {b + 4}V{YC + 62}" '
           f'stroke="{INK}" stroke-width="4"/>')
for y, color, dash in [(YC - WS / 2, RED, ""), (YC + WS / 2, BLUE, "7 4")]:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{XP} {a}L{XS + 4} {y}L{XP} {b}" stroke="{color}" stroke-width="1.8" '
               f'fill="none"{d}/>')
ends = "l-4 7m4 -7l4 7"
for x, y1, y2, s, dx in [(XS - 17, YC - WS / 2, YC + WS / 2, "w", -15),
                         (XP + 16, a, b, "d", 8)]:
    out.append(f'<path d="M{x} {y1}V{y2}M{x - 4} {y1 + 7}l4 -7l4 7M{x - 4} {y2 - 7}l4 7l4 -7" '
               f'stroke="{INK}" fill="none"/>')
    out.append(text(x + dx, YC + 4, it(s)))
out.append(f'<path d="M{XS} 150H{XP}M{XS + 7} 146l-7 4l7 4M{XP - 7} 146l7 4l-7 4" '
           f'stroke="{INK}" fill="none"/>')
out.append(text((XS + XP) / 2 - 5, 144, it("D")))
out.append(text(XS - 24, 30, "source"))
out.append(text(XP + 12, 24, "slits"))

# --- Left, bottom: fringes, intensity in units of its mean ---
FX0, FX1, FY0, FH = 50, 262, 310, 105


def fringe(x, v):
    return FY0 - FH * (1 + v * cos(2 * pi * 3 * x)) / 2


out.append(f'<path d="M{FX0} {FY0 - FH - 6}V{FY0}H{FX1}" stroke="{INK}" fill="none"/>')
for u, color, dash in [(0, RED, ""), (0.5, BLUE, "7 4"), (1, INK, "2 4")]:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{FX0 + (x + 0.5) * (FX1 - FX0):.1f},{fringe(x, strip(u)):.1f}"
                   for x in (i / 90 - 0.5 for i in range(91)))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="1.8" fill="none"{d}/>')
out.append('<text transform="translate(34 257) rotate(-90)" text-anchor="middle">intensity</text>')
out.append(text((FX0 + FX1) / 2, FY0 + 19, "position on the screen", "middle"))
for dy, s, color in [(-88, "V = 1", RED), (-68, "V = 0.64", BLUE), (-48, "V = 0", INK)]:
    out.append(text(FX1 + 8, FY0 + dy, s, "start", color))

# --- Right: visibility ---
X0, X1, Y0, Y1 = 392, 642, 292, 34


def px(u):
    return X0 + u / 2.6 * (X1 - X0)


def py(v):
    return Y0 - v * (Y0 - Y1)


ticks = "".join(f"M{px(u / 2):.1f} {Y0}v4" for u in range(6))
ticks += "".join(f"M{X0} {py(v / 4):.1f}h-4" for v in range(5))
out.append(f'<path d="M{X0} {Y1 - 6}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
for f, color, dash in [(strip, RED, ""), (disc, BLUE, "7 4")]:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{px(u):.1f},{py(abs(f(u))):.1f}" for u in (i / 50 for i in range(131)))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" fill="none"{d}/>')
out.append(text(px(0.45), py(0.5), "strip", "end", RED))
out.append(text(px(0.72), py(0.55), "disc", "start", BLUE))
out.append(f'<path d="M{px(1.22):.1f} {py(0.02):.1f}V{py(0.27):.1f}" stroke="{INK}" '
           f'stroke-dasharray="2 4"/>')
out.append(text(px(1.22), py(0.29), "disc: zero at 1.22"))
for u in (0, 1, 2):
    out.append(text(px(u), Y0 + 19, u, "middle"))
for v in (0, 0.5, 1):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v:g}", "end"))
out.append(text(X0, Y0 + 42, f'slit separation {it("d")} × angular size / {it("λ")}'))
out.append(f'<text transform="translate(358 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           'visibility</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
