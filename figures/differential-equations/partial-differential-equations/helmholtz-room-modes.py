"""Why a closed region selects frequencies: sound between rigid walls.

Left: solutions cos(k x) of the one-dimensional Helmholtz equation that are flat at the wall x = 0,
at three frequencies; only one is flat at the wall x = 5 m too. Right: four modes on the floor plan of a
5 m by 4 m room with rigid walls; dashed lines are nodes, + and - the signs of the pressure.

Used by content/differential-equations/partial-differential-equations/helmholtz-equation.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/helmholtz-room-modes.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


C, LX, LY = 343.0, 5.0, 4.0
px = lambda x: 46 + 46 * x
for f, base, color, dash, ok in ((25, 76, OCHRE, "7 4", False), (34.3, 164, GREEN, "", True), (45, 252, RED, "2 4", False)):
    k = 2 * pi * f / C
    path(f"M{px(0):.1f} {base}H{px(LX):.1f}", INK, 0.7, "2 3")
    line([(px(LX * i / 24), base - 28 * cos(k * LX * i / 24)) for i in range(25)], color, 2.4, dash)
    ye, m = base - 28 * cos(k * LX), 28 * k * sin(k * LX) / 46      # tangent at the far wall
    path(f"M{px(LX) - 15:.1f} {ye - 15 * m:.1f}L{px(LX) + 15:.1f} {ye + 15 * m:.1f}", INK, 1.4)
    text(px(LX) + 22, base - 6, f"{f:g} Hz", "start", color)
    text(px(LX) + 22, base + 10, "flat: fits" if ok else "tilted: no", "start", color)
path(f"M{px(0):.1f} 36V292M{px(LX):.1f} 36V292", INK, 4)
text(px(0), 309, "wall, 0 m")
text(px(LX), 309, "wall, 5 m")
text(172, 20, "pressure between two rigid walls")

S = 27.0
for i, (m, n) in enumerate(((1, 0), (0, 1), (1, 1), (2, 0))):
    x0, y0 = 366 + 156 * (i % 2), 38 + 140 * (i // 2)
    w, h = S * LX, S * LY
    path(f"M{x0} {y0}h{w:.0f}v{h:.0f}h{-w:.0f}z", INK, 2)
    xs = [(2 * j + 1) / (2 * m) for j in range(m)] if m else []
    ys = [(2 * j + 1) / (2 * n) for j in range(n)] if n else []
    for a in xs:
        path(f"M{x0 + a * w:.1f} {y0}v{h:.0f}", INK, 1.4, "5 3")
    for b in ys:
        path(f"M{x0} {y0 + b * h:.1f}h{w:.0f}", INK, 1.4, "5 3")
    ex, ey = [0, *xs, 1], [0, *ys, 1]
    for a in range(len(ex) - 1):
        for b in range(len(ey) - 1):
            wd, ht = (ex[a + 1] - ex[a]) * w, (ey[b + 1] - ey[b]) * h
            plus = (a + b) % 2 == 0
            if plus:
                out.append(f'<rect x="{x0 + ex[a] * w:.1f}" y="{y0 + ey[b] * h:.1f}" width="{wd:.1f}" '
                           f'height="{ht:.1f}" fill="{BLUE}" fill-opacity="0.18"/>')
            text(x0 + ex[a] * w + wd / 2, y0 + ey[b] * h + ht / 2 + 7, "+" if plus else "−",
                 color=BLUE if plus else RED, extra=' font-size="20"')
    f = C / 2 * hypot(m / LX, n / LY)
    text(x0 + w / 2, y0 + h + 17, f"({m}, {n}): {f:.1f} Hz")
text(512, 20, "modes on a 5 m × 4 m floor plan")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
