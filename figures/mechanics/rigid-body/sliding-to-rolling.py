"""A bowling ball launched without spin goes from sliding to rolling.

Launch speed 8 m/s, kinetic friction 0.10, g = 9.81 m/s^2: v falls at mu g, omega R grows at
(5/2) mu g, and they meet at 5/7 of the launch speed after 2.33 s.
Used by content/mechanics/rigid-body/rolling-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/sliding-to-rolling.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 280


def it(s, sub=""):
    """Italic symbol with an optional upright subscript."""
    tail = f'<tspan dy="4" font-size="11">{sub}</tspan><tspan dy="-4">&#8203;</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}" fill="none"{d}/>')


def poly(pts, color=INK, w=2, dash="", fill="none", extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}" fill="{fill}"{d}{extra}/>'


def dot(x, y, color=INK, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

G, MU, V0 = 9.81, 0.10, 8.0
T = 2 * V0 / (7 * MU * G)
VF = 5 / 7 * V0


def gx(t):
    return 70 + t / 4 * 560


def gy(v):
    return 225 - v / 8.5 * 200


out.append(poly([(gx(0), gy(8.5)), (gx(0), gy(0)), (gx(4), gy(0))], INK, 1.2))
for t in range(5):
    out.append(line(gx(t), gy(0), gx(t), gy(0) + 4) + text(gx(t), gy(0) + 18, str(t)))
for v in range(0, 9, 2):
    out.append(line(gx(0) - 4, gy(v), gx(0), gy(v)) + text(gx(0) - 8, gy(v) + 4, str(v), INK, "end"))
out.append(line(gx(T), gy(0), gx(T), gy(8.2), INK, 1, "4 3"))
out.append(poly([(gx(0), gy(V0)), (gx(T), gy(VF)), (gx(4), gy(VF))], BLUE, 2.8))
out.append(poly([(gx(0), gy(0)), (gx(T), gy(VF))], RED, 2.8, "7 4"))
out.append(dot(gx(T), gy(VF), INK, 5))
out.append(text(gx(0.95), gy(7.1) - 12, f'{it("v")}, speed of the centre', BLUE, "start"))
out.append(text(gx(0.78), gy(1.0), f'{it("ω")}{it("R")}, rim speed due to spin', RED, "start"))
out.append(text(gx(T) + 10, gy(4.5), f'{it("v")} = {it("ω")}{it("R")} = 5.71 m/s', INK, "start"))
out.append(text(gx(0.12), gy(4.4), "sliding", INK, "start") + text(gx(3.2), gy(6.6), "rolling"))
out.append(text(gx(T) + 6, gy(0.4), f"{T:.2f} s", INK, "start"))
out.append(text(gx(2), 268, "time (s)"))
out.append(text(0, 0, "speed (m/s)", INK, "middle", ' transform="translate(24 125) rotate(-90)"'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
