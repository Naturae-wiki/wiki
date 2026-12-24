"""Left: an observer at P and a moving source. The past light cone of P meets the source's world line
once, at the retarded event; the future cone meets it at the advanced event.
Right: signal at distance r from a flash at t = 0, in one, two and three space dimensions.
Used by content/differential-equations/greens-functions/retarded-and-advanced-greens-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/greens-functions/light-cone-and-wave-tails.py
"""
from math import hypot, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def text(x, y, s, color=INK, anchor="start", size=12):
    """A label; *x* in the string is set in italics."""
    parts = s.replace("-", "−").split("*")
    s = "".join(f'<tspan font-style="italic">{p}</tspan>' if i % 2 else p
                for i, p in enumerate(parts))
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.0, dash=""):
    """A polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def dot(x, y, color=INK, hollow=False):
    fill = "white" if hollow else color
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """A straight arrow from (x0, y0) to (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    tip = f"{x1:.1f},{y1:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}"
    return line([(x0, y0), (bx, by)], color, width) + f'<polygon points="{tip}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: x and ct in the same units; the source moves slower than light ---
S, CX, CY = 26, 218, 152
sx, sy = lambda x: CX + S * x, lambda ct: CY - S * ct
source = lambda ct: -3.0 + 0.6 * sin(0.9 * ct)    # position; top speed 0.54 c
out.append(text(160, 16, "Which moments of the source count?", anchor="middle", size=13))


def crossing(sign):
    """ct at which the source is at light distance from P, in the past (-1) or the future (+1)."""
    lo, hi = 0.0, 5.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if abs(source(sign * mid)) > mid else (lo, mid)
    return sign * lo


R = 4.3
out.append(f'<polygon points="{sx(0)},{sy(0)} {sx(-R):.1f},{sy(-R):.1f} {sx(R):.1f},{sy(-R):.1f}" fill="{RED}" fill-opacity="0.10"/>')
out.append(line([(sx(-R), sy(-R)), (sx(0), sy(0)), (sx(R), sy(-R))], RED, 1.8))
out.append(line([(sx(-R), sy(R)), (sx(0), sy(0)), (sx(R), sy(R))], BLUE, 1.5, "6 4"))
out.append(line([(sx(source(i / 4)), sy(i / 4)) for i in range(-18, 19)], INK, 2))
for sign, color, name in ((-1, RED, "retarded"), (1, BLUE, "advanced")):
    ct = crossing(sign)
    out.append(dot(sx(source(ct)), sy(ct), color, sign > 0))
    out.append(text(sx(source(ct)) - 10, sy(ct) + (5 if sign < 0 else 5), name, color, "end"))
out.append(dot(sx(0), sy(0)))
out.append(text(sx(0) + 11, sy(0) + 4, "P, now"))
out.append(text(sx(0), sy(-3.4), "past light cone", RED, "middle"))
out.append(text(sx(0), sy(3.4) + 4, "future light cone", BLUE, "middle"))
out.append(text(sx(-3) - 10, sy(0) + 4, "source", INK, "end"))
out.append(arrow(24, sy(-4.6), 24, sy(4.6), INK, 1) + text(30, sy(4.4), "*ct*"))
out.append(arrow(24, sy(-4.6), sx(4.4), sy(-4.6), INK, 1) + text(sx(4.4), sy(-4.6) + 16, "*x*", INK, "end"))

# --- Right: response at distance r against ct/r ---
px = lambda tau: 410 + 56 * tau
out.append(text(520, 16, "Signal at distance *r* from a flash", anchor="middle", size=13))
ROWS = ((104, "3D: a pulse, then silence", RED), (186, "2D: a pulse with a tail", BLUE), (268, "1D: a step that stays", GREEN))
for row, label, color in ROWS:
    out.append(line([(px(0), row - 58), (px(0), row), (px(4.2), row)]))
    out.append(text(px(1.3), row - 46, label, color))
out.append(line([(px(0), 104), (px(1), 104)], RED, 2.4) + arrow(px(1), 104, px(1), 48, RED, 2.4))
out.append(line([(px(1), 104), (px(4.2), 104)], RED, 2.4))
taus = [1.012, 1.02, 1.03, 1.05, 1.08, 1.12, 1.18, 1.25, 1.4, 1.6, 1.8, 2, 2.4, 2.8, 3.2, 3.7, 4.2]
out.append(line([(px(0), 186), (px(1), 186), (px(1), 128)] +
                [(px(t), 186 - 9 / sqrt(t * t - 1)) for t in taus], BLUE, 2.2))
out.append(line([(px(0), 268), (px(1), 268), (px(1), 236), (px(4.2), 236)], GREEN, 2.4))
out.append(line([(px(1), 44), (px(1), 272)], INK, 1, "2 4"))
for tau in range(5):
    out.append(line([(px(tau), 268), (px(tau), 272)]) + text(px(tau), 285, f"{tau}", anchor="middle"))
out.append(text(px(2.1), 303, "time after the flash, *ct*/*r*", anchor="middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
