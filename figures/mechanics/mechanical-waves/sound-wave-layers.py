"""Layers of a medium displaced by a longitudinal harmonic wave.

Top: equally spaced layers at rest and the same layers displaced by u = u0 cos(kx). Bottom: the
displacement and the pressure change, -B du/dx, against position.
Used by content/mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/sound-wave-layers.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 340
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


X0, LEN, WAVES = 96, 540, 2           # pixels, number of wavelengths shown
LAM = LEN / WAVES
U0 = 20                               # displacement amplitude in pixels (greatly exaggerated)
N = 54
for y0, moved in ((26, False), (84, True)):
    d = ""
    for i in range(N + 1):
        x = LEN * i / N
        d += f"M{X0 + x + (U0 * cos(2 * pi * x / LAM) if moved else 0):.1f} {y0}v40"
    path(d, INK if not moved else BLUE, 1.2)
text(8, 50, "at rest")
text(8, 108, "displaced", BLUE)
Y1, A = 238, 48
path(f"M{X0} {Y1}h{LEN}")
xs = [LEN * i / 72 for i in range(73)]
curve([(X0 + x, Y1 - A * cos(2 * pi * x / LAM)) for x in xs], BLUE, 2)
curve([(X0 + x, Y1 - A * sin(2 * pi * x / LAM)) for x in xs], RED, 2, "8 4")
text(8, Y1 - A + 4, f'{it("u")} (solid)', BLUE)
text(8, Y1 - 2, f'{it("δp")} (dashed)', RED)
for i, name in enumerate(("compressed", "stretched", "compressed", "stretched")):
    x = X0 + LAM * (0.25 + 0.5 * i)
    path(f"M{x:.1f} 152V{Y1 + A}", OCHRE, 1.2, "2 3")
    text(x, 146, name, INK, "middle")
for i in range(4):
    x = X0 + LAM * 0.5 * i
    s = 1 if i % 2 == 0 else -1
    arrow(x + (0 if s > 0 else 0), 164, x + 24 * s, 164, BLUE)
path(f"M{X0} 306v8M{X0 + LAM:.0f} 306v8M{X0} 310H{X0 + LAM:.0f}")
text(X0 + LAM / 2, 326, f'one wavelength {it("λ")}', INK, "middle")
arrow(520, 310, 600, 310)
text(560, 326, "wave travels", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
