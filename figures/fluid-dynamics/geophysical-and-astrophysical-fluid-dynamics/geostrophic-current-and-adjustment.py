"""Geostrophic balance in the sea, and how a flow reaches it.

Left: section through a current in the northern hemisphere, looking downstream (the two-layer
example of the page: surface 1 m higher and light layer 514 m deeper on the right over 100 km).
Right: a step in the level of the sea, released from rest in a rotating frame, ends in the state
eta = eta0 sgn(x) (1 - exp(-|x|/a)) with a current exp(-|x|/a) along the step, a = sqrt(gH)/|f|.
Used by content/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 340


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def arrow(x0, x1, y, color):
    """Horizontal arrow."""
    s = 9 if x1 > x0 else -9
    return (f'<path d="M{x0} {y}H{x1 - s}" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x1} {y}l{-s} -4v8z" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: section. Interface depth from 200 m to 714 m over the 100 km between XA and XB ---
X0, X1, XA, XB, TOP, BOT = 20, 300, 70, 250, 62, 300
SC = .27                                     # pixels per metre of depth
za, zb = TOP + 200 * SC + 8, TOP + 714 * SC
ya, yb = TOP + 10, TOP - 8                   # sea surface, vertical scale strongly exaggerated
out.append(text(160, 18, "Section, looking downstream"))
out.append(f'<path d="M{X0} {ya}H{XA}L{XB} {yb}H{X1}V{zb:.0f}H{XB}L{XA} {za:.0f}H{X0}Z" '
           f'fill="{BLUE}" fill-opacity=".10"/>')
out.append(f'<path d="M{X0} {za:.0f}H{XA}L{XB} {zb:.0f}H{X1}V{BOT}H{X0}Z" fill="{BLUE}" '
           f'fill-opacity=".28"/>')
out.append(f'<path d="M{X0} {ya}H{XA}L{XB} {yb}H{X1}" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{X0} {za:.0f}H{XA}L{XB} {zb:.0f}H{X1}" stroke="{INK}" stroke-width="1.6" '
           f'stroke-dasharray="7 4"/>')
cx, cy = 160, 110
out.append(f'<circle cx="{cx}" cy="{cy}" r="9" stroke="{RED}" stroke-width="2"/>'
           f'<path d="M{cx - 6} {cy - 6}l12 12m0 -12l-12 12" stroke="{RED}" stroke-width="2"/>')
out.append(arrow(cx - 13, cx - 66, cy, GREEN) + arrow(cx + 13, cx + 66, cy, INK))
out.append(text(cx - 74, cy - 9, "pressure", GREEN) + text(cx + 62, cy - 9, "Coriolis", INK))
out.append(text(cx + 26, cy + 28, "current, away from you", RED))
out.append(text(296, 186, "light water", INK, "end"))
out.append(text(34, 230, "dense water, at rest", INK, "start"))
out.append(text(28, 48, "sea surface", BLUE, "start"))
out.append(f'<path d="M{XA} {BOT + 10}H{XB}m0 -4v8M{XA} {BOT + 6}v8" stroke="{INK}"/>')
out.append(text(160, BOT + 28, "100 km"))

# --- Right: adjustment ---
C, SX = 500, 42                              # column of x = 0, pixels per deformation radius


def curve(fun, y0, sy):
    pts = [(-3 + i / 8) for i in range(49)]
    return " ".join(f"{C + SX * x:.1f},{y0 - sy * fun(x):.1f}" for x in pts)


def level(x):
    return (1 if x > 0 else -1) * (1 - exp(-abs(x)))


Y1, Y2 = 102, 280
out.append(text(C, 18, "After the release of a step"))
out.append(f'<path d="M{C - 3 * SX} {Y1}h{6 * SX}M{C - 3 * SX} {Y2}h{6 * SX}M{C} 40V{Y2}" '
           f'stroke="{INK}" stroke-width=".7"/>')
out.append(f'<path d="M{C - 3 * SX} {Y1 + 48}H{C}V{Y1 - 48}H{C + 3 * SX}" stroke="{INK}" '
           f'stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<polyline points="{curve(level, Y1, 48)}" stroke="{BLUE}" stroke-width="2.4"/>')
out.append(f'<polyline points="{curve(lambda x: exp(-abs(x)), Y2, 72)}" stroke="{RED}" '
           f'stroke-width="2.4"/>')
out.append(text(C - 8, 48, "level at the start", INK, "end"))
out.append(text(C + 56, 92, "final level", BLUE, "start"))
out.append(text(C + 32, 226, "final current", RED, "start"))
out.append(text(C + 32, 242, "along the step", RED, "start"))
ticks = "".join(f"M{C + SX * i} {Y2}v5" for i in range(-3, 4))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for i in range(-3, 4):
    out.append(text(C + SX * i, Y2 + 19, str(i).replace("-", "−")))
out.append(text(C, Y2 + 40, "distance from the step, in units of a"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
