"""Proof of the Clausius inequality with numbers: one auxiliary reservoir feeds everything.

A cyclic system X exchanges heat with three reservoirs. Three reversible engines, working from an
auxiliary reservoir at T0, put back into each reservoir what X takes from it.
Used by content/thermodynamics/second-law/clausius-inequality.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/clausius-inequality-proof.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


T0 = 1200
STAGES = [(600, 600, RED), (400, 200, OCHRE), (300, -500, BLUE)]   # T_i in K, heat Q_i absorbed by X in J
COLS = (120, 280, 440)
Q0 = [T0 * q // t for t, q, _ in STAGES]        # heat each engine draws from the auxiliary reservoir
WX = sum(q for _, q, _ in STAGES)               # work done by X
WE = [a - q for a, (_, q, _) in zip(Q0, STAGES)]  # work done by each engine


def num(v):
    return str(v).replace("-", "−")


def box(x, y, w, h, color, fill):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{color}" stroke-width="1.5"/>')


def flow(x, ya, yb, q, color):
    """Heat arrow in its real direction (down if q > 0), with the amount beside it."""
    arrow(x, *((ya, x, yb) if q > 0 else (yb, x, ya)), color)
    text(x + 9, (ya + yb) / 2 + 4, f"{abs(q)} J", color, "start")


box(50, 24, 460, 32, INK, "#eee9df")
text(280, 45, f"auxiliary reservoir, {T0} K")
for x, (t, q, c), a, w in zip(COLS, STAGES, Q0, WE):
    flow(x, 59, 104, a, c)
    out.append(f'<circle cx="{x}" cy="127" r="21" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    text(x, 132, "C")
    text(x + 27, 131, f"work {num(w)} J", INK, "start", ' font-size="11.5"')
    flow(x, 150, 195, q, c)
    box(x - 50, 198, 100, 28, c, "#fff")
    text(x, 217, f"{t} K", c)
    flow(x, 229, 274, q, c)
box(50, 277, 460, 34, INK, "#eee9df")
text(280, 299, "system X, one full cycle")
text(523, 299, f"work {num(WX)} J", INK, "start", ' font-size="11.5"')
text(523, 45, f"gives {num(sum(Q0))} J", INK, "start", ' font-size="11.5"')
text(330, 341, "Balance: every reservoir in the middle row, every engine C and X are back where they began.")
text(330, 363, f"Heat drawn from the {T0} K reservoir: {Q0[0]} + {Q0[1]} − {-Q0[2]} = {num(sum(Q0))} J")
text(330, 385, f"Net work done: {WE[0]} + {WE[1]} − {-WE[2]} + {WX} = {num(sum(WE) + WX)} J, so work was only consumed")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
