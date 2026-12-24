"""A skydiver falling from rest with quadratic drag: speed (left) and the two forces (right) against time.

80 kg, terminal speed 55 m/s: v = vt tanh(g t / vt) and drag = m g tanh^2(g t / vt).

Used by content/mechanics/newtonian-dynamics/terminal-velocity.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/skydiver-fall.py
"""
from math import atanh, hypot, tanh
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 310
G, M, VT = 9.81, 80.0, 55.0
TAU = VT / G                        # time scale, 5.6 s
T_MAX, Y0, Y1 = 20, 252, 30
LEFTS, WID, TOPS = (50, 390), 255, (70, 1000)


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


def px(k, t):
    return LEFTS[k] + t / T_MAX * WID


def py(k, v):
    return Y0 - v / TOPS[k] * (Y0 - Y1)


def v(t):
    return VT * tanh(t / TAU)


def drag(t):
    return M * G * tanh(t / TAU) ** 2


ts = [i / 2 for i in range(41)]
gap = [(px(1, t), py(1, drag(t))) for t in ts] + [(px(1, 20), py(1, M * G)), (px(1, 0), py(1, M * G))]
out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in gap) + f'" fill="{GREEN}" opacity="0.18"/>')
for k, (name, ticks) in enumerate((("speed, m/s", range(0, 61, 20)), ("force, N", range(0, 801, 200)))):
    out.append(line(px(k, 0), Y1, px(k, 0), Y0) + line(px(k, 0), Y0, px(k, T_MAX), Y0))
    for t in range(0, 21, 5):
        out.append(line(px(k, t), Y0, px(k, t), Y0 + 4) + text(px(k, t), Y0 + 17, str(t), INK, "middle"))
    for q in ticks:
        out.append(line(px(k, 0), py(k, q), px(k, 0) - 4, py(k, q)) + text(px(k, 0) - 7, py(k, q) + 4, str(q), INK, "end"))
    out.append(text(px(k, 10), Y0 + 38, "time since the jump, s", INK, "middle") + text(px(k, 0) - 30, 16, name))

out.append(line(px(0, 0), py(0, VT), px(0, 20), py(0, VT), INK, 1, "6 4"))
out.append(text(px(0, 20), py(0, VT) - 7, f'terminal speed {VT:.0f} m/s', INK, "end"))
out.append(line(px(0, 0), py(0, 0), px(0, 70 / G), py(0, 70), INK, 1.6, "2 3"))
out.append(text(px(0, 5.3), py(0, 63), "no air", INK, "end"))
out.append(poly([(px(0, t), py(0, v(t))) for t in ts], RED, 2.6))
for frac in (0.5, 0.9, 0.99):
    t = TAU * atanh(frac)
    out.append(f'<circle cx="{px(0, t):.1f}" cy="{py(0, v(t)):.1f}" r="4" fill="{RED}"/>')
    out.append(text(px(0, t) + 7, py(0, v(t)) + 17, f"{frac * 100:.0f} % at {t:.1f} s", RED, "start" if frac < 0.95 else "middle"))
out.append(line(px(1, 0), py(1, M * G), px(1, 20), py(1, M * G), INK, 2, "6 4"))
out.append(text(px(1, 0) + 8, py(1, M * G) - 7, f"weight {M * G:.0f} N, down"))
out.append(poly([(px(1, t), py(1, drag(t))) for t in ts], BLUE, 2.6))
out.append(text(px(1, 7.2), py(1, 480), "drag, up", BLUE))
out.append(text(px(1, 0.6), py(1, 590), "net", GREEN) + text(px(1, 0.6), py(1, 530), "force", GREEN))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
