"""A group of deep-water waves at seven instants, one period of the central wave apart.

The packet is a sum of harmonic waves with omega = sqrt(g k), in units where the central wave
has wavelength 1 and period 1, so its crests move at 1 and the group at 1/2.
Used by content/mechanics/mechanical-waves/phase-and-group-velocity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/wave-group-snapshots.py
"""
from math import cos, exp, hypot, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 400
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


SIGMA = 1.3                       # width of the group at t = 0, in wavelengths
X0, SCALE = 40, 62                # pixels
XMAX = 9.4
KS = [0.4 + 0.02 * i for i in range(61)]                     # wavenumber / central wavenumber
AMP = [exp(-((k - 1) * 2 * pi * SIGMA) ** 2 / 2) for k in KS]
START = 3.2                       # centre of the group at t = 0


def y(x, t):
    """Displacement; the tracked crest is at the centre of the group when t = 3."""
    s = sum(a * cos(2 * pi * (k * (x - START - 1.5) - sqrt(k) * (t - 3))
                    ) for k, a in zip(KS, AMP))
    return s / sum(AMP)


def row(t):
    return 62 + 46 * t


def px(x):
    return X0 + SCALE * x


for t in range(7):
    curve([(px(i / 14), row(t) - 19 * y(i / 14, t)) for i in range(int(14 * XMAX) + 1)], BLUE, 1.4)
    text(X0 - 8, row(t) + 4, f"{t}", INK, "end")
curve([(px(START + 0.5 * t), row(t)) for t in (-0.6, 6.6)], RED, 2, "8 4")
curve([(px(START + 1.5 + t - 3), row(t) - 19 * y(START + 1.5 + t - 3, t)) for t in range(7)],
      GREEN, 1.2)
for t in range(7):
    xc = START + 1.5 + t - 3
    out.append(f'<circle cx="{px(xc):.1f}" cy="{row(t) - 19 * y(xc, t):.1f}" r="4" fill="{GREEN}"/>')
text(X0 - 30, 22, f'time / {it("P")}')
text(px(START + 0.5 * -0.6) + 8, 26, f'centre of the group: speed {sub("v", "g")} = {sub("v", "p")}/2', RED)
text(px(9.4), 222, f'one crest: speed {sub("v", "p")}', GREEN, "end")
arrow(560, 378, 620, 378)
text(552, 382, f'{it("x")}', INK, "end")
path(f"M{px(0)} 372v8M{px(1)} 372v8M{px(0)} 376H{px(1)}")
text(px(1) + 8, 380, f'{it("λ")}')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
