"""Friction and acceleration of a block released from rest, against the angle of the slope.

Left: friction force over the weight mg. Right: acceleration over g. Coefficients 0.40 (static), 0.30 (kinetic).

Used by content/mechanics/newtonian-dynamics/inclined-plane.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/inclined-plane-angle.py
"""
from math import atan, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 300
MU_S, MU_K = 0.40, 0.30
TH_C = degrees(atan(MU_S))      # angle of repose
Y0, Y1, TOP = 246, 30, 0.9      # rows of the bottom and top of the plots, top value
LEFTS, WID, TH_MAX = (50, 385), 255, 60


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Small lowered index."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def line(x1, y1, x2, y2, color=INK, width=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.4, dash=""):
    """Arrow whose tip is exactly at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    h = min(9, 0.6 * n)
    bx, by = x2 - h * ux, y2 - h * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} "
            f"{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}")
    return line(x1, y1, bx, by, color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def rect(x, y, w, h, fill=FILL, stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"/>'


def poly(pts, color, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def px(k, th):
    return LEFTS[k] + th / TH_MAX * WID


def py(v):
    return Y0 - v / TOP * (Y0 - Y1)


def curve(k, f, a, b, step=3):
    ths = [a] + [t for t in range(0, TH_MAX + 1, step) if a < t < b] + [b]
    return [(px(k, t), py(f(radians(t)))) for t in ths]


for k, name in enumerate((f'friction / {it("mg")}', f'acceleration / {it("g")}')):
    out.append(line(px(k, 0), Y1, px(k, 0), Y0) + line(px(k, 0), Y0, px(k, TH_MAX), Y0))
    for t in range(0, 61, 15):
        out.append(line(px(k, t), Y0, px(k, t), Y0 + 4) + text(px(k, t), Y0 + 17, f"{t}°", INK, "middle"))
    for v in (0, 0.2, 0.4, 0.6, 0.8):
        out.append(line(px(k, 0), py(v), px(k, 0) - 4, py(v)) + text(px(k, 0) - 7, py(v) + 4, f"{v:g}", INK, "end"))
    out.append(text(px(k, 30), Y0 + 38, f'slope angle {it("θ")}', INK, "middle"))
    out.append(text(px(k, 0) - 30, 16, name))
    out.append(line(px(k, TH_C), Y0, px(k, TH_C), py(0.72), OCHRE, 1.2, "2 3"))
    out.append(text(px(k, TH_C), py(0.72) - 6, f"{TH_C:.1f}°", OCHRE, "middle"))
    out.append(text(px(k, TH_C / 2), Y0 - 8 if k == 0 else Y0 - 10, "at rest", INK, "middle"))

# Friction
out.append(poly(curve(0, sin, 0, 60), INK, 1.4, "6 4"))
out.append(poly(curve(0, sin, 0, TH_C), RED, 2.6))
out.append(poly(curve(0, lambda t: MU_K * cos(t), TH_C, 60), RED, 2.6))
out.append(text(px(0, 45), py(0.80), f'sin {it("θ")}', INK, "end"))
out.append(text(px(0, 40), py(0.31), f'sliding: {it("μ")}{sub("k")} cos {it("θ")}', RED))
# Acceleration
out.append(poly(curve(1, sin, 0, 60), INK, 1.4, "6 4"))
out.append(line(px(1, 0), Y0, px(1, TH_C), Y0, BLUE, 3.4))
out.append(poly(curve(1, lambda t: sin(t) - MU_K * cos(t), TH_C, 60), BLUE, 2.6))
out.append(text(px(1, 45), py(0.80), "no friction", INK, "end"))
out.append(text(px(1, 42), py(0.34), "with friction", BLUE))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
