"""Atwood machine: free-body diagrams to scale for 3 kg and 2 kg, and how a and T depend on the mass ratio.

Used by content/mechanics/newtonian-dynamics/connected-bodies.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/atwood-machine-forces.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 330
G = 9.81
M1, M2 = 3.0, 2.0
A = (M1 - M2) / (M1 + M2) * G
T = 2 * M1 * M2 / (M1 + M2) * G
S = 2.5                            # pixels per newton
X0, X1, R_MAX = 395, 640, 8.0      # plot columns, largest mass ratio
Y0, Y1 = 286, 26                   # rows of the values -1 and 2.2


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


# --- Machine ---
out.append(f'<circle cx="176" cy="40" r="32" fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<circle cx="176" cy="40" r="3" fill="{INK}"/>' + line(176, 40, 176, 2, INK, 1.5))
for x, m, y, side, name in ((144, M1, 190, -1, "1"), (208, M2, 150, 1, "2")):
    h = 34
    out.append(line(x, 40, x, y, INK, 1))
    out.append(rect(x - 21, y, 42, h) + text(x, y + 21, f'{it("m")}{sub(name)}', INK, "middle"))
    out.append(arrow(x, y, x, y - T * S, BLUE, 3))
    out.append(arrow(x, y + h, x, y + h + m * G * S))
    anchor = "end" if side < 0 else "start"
    out.append(text(x + 9 * side, y - T * S / 2 + 4, f'{it("T")} = {T:.1f} N', BLUE, anchor))
    out.append(text(x + 9 * side, y + h + 44, f'{it("m")}{sub(name)}{it("g")} = {m * G:.1f} N', INK, anchor))
    d = -side * 17
    xa = x + side * 40
    out.append(arrow(xa, y + 17 - d, xa, y + 17 + d, RED, 2, "5 3"))
    out.append(text(xa + 8 * side, y + 21, f'{it("a")} = {A:.2f} m/s²', RED, anchor))


# --- Dependence on the mass ratio ---
def px(r):
    return X0 + r / R_MAX * (X1 - X0)


def py(v):
    return Y0 - (v + 1) / 3.2 * (Y0 - Y1)


rs = [0, 0.1, 0.2, 0.35, 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8]
out.append(line(X0, Y1, X0, Y0) + line(X0, py(0), X1, py(0)))
for v in (-1, 0, 1, 2):
    out.append(line(X0, py(v), X0 - 4, py(v)) + text(X0 - 7, py(v) + 4, str(v).replace("-", "−"), INK, "end"))
for r in range(1, 9):
    out.append(line(px(r), py(0), px(r), py(0) + 4) + text(px(r), py(0) + 17, str(r), INK, "middle"))
out.append(line(X0, py(1), X1, py(1), RED, 1, "2 4") + line(X0, py(2), X1, py(2), BLUE, 1, "2 4"))
out.append(poly([(px(r), py((r - 1) / (r + 1))) for r in rs], RED, 2.4, "7 4"))
out.append(poly([(px(r), py(2 * r / (r + 1))) for r in rs], BLUE, 2.4))
q = M1 / M2
out.append(f'<circle cx="{px(q):.1f}" cy="{py((q - 1) / (q + 1)):.1f}" r="4" fill="{RED}"/>'
           f'<circle cx="{px(q):.1f}" cy="{py(2 * q / (q + 1)):.1f}" r="4" fill="{BLUE}"/>')
out.append(text(px(3.6), py(1.36), f'tension, {it("T")} / {it("m")}{sub("2")}{it("g")}', BLUE))
out.append(text(px(3.6), py(0.36), f'acceleration, {it("a")} / {it("g")}', RED))
out.append(text((X0 + X1) / 2, py(0) + 38, f'mass ratio {it("m")}{sub("1")} / {it("m")}{sub("2")}', INK, "middle"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
