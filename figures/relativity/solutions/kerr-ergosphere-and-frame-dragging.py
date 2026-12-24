"""Kerr black hole with a = 0.45 r_s (90% of the maximum spin). Lengths in units of r_s.

Left: section through the rotation axis, drawn with x = sqrt(r^2 + a^2) sin(theta), z = r cos(theta):
outer edge of the ergosphere, the two horizons and the two points where the ring singularity is cut.
Right: largest and smallest angular velocity allowed at fixed r on the equator, and that of a body
with zero angular momentum. All curves meet at the horizon.
Used by content/relativity/solutions/kerr-solution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/kerr-ergosphere-and-frame-dragging.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 680, 350
A = 0.45
RP, RM = 0.5 + sqrt(0.25 - A * A), 0.5 - sqrt(0.25 - A * A)
S, CX, CY = 118, 165, 165


def point(r, th):
    return CX + S * sqrt(r * r + A * A) * sin(th), CY - S * r * cos(th)


def omega(r):
    """(smallest, zero angular momentum, largest) c^-1 dphi/dt on the equator."""
    gpp = r * r + A * A + A * A / r
    root = sqrt(max(r * r - r + A * A, 0))
    return (A / r - root) / gpp, A / r / gpp, (A / r + root) / gpp


def rx(r):
    return 400 + (r - 0.5) / 2.5 * 250


def ry(w):
    return 200 - w * 170


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def path(pts, color, dash="", fill="none", close=False):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    return f'<path d="{p}" fill="{fill}" stroke="{color}" stroke-width="2"{d}/>'


MID = ' text-anchor="middle"'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
ths = [2 * pi * i / 72 for i in range(72)]
o.append(path([point(0.5 + sqrt(0.25 - (A * cos(t)) ** 2), t) for t in ths], OCHRE, "8 4", "#f3e3c6", True))
o.append(path([point(RP, t) for t in ths], RED, "", "#e3c9c2", True))
o.append(path([point(RM, t) for t in ths], BLUE, "2 3", "none", True))
for s in (1, -1):
    o.append(f'<circle cx="{CX + s * S * A:.1f}" cy="{CY}" r="4"/>')
o.append(f'<path d="M{CX} 22V308" stroke="{INK}" stroke-dasharray="10 4 2 4"/>')
o.append(f'<path d="M{CX - 16} 36a16 5 0 0 0 32 0M{CX + 11} 41l5 -5l3 6" fill="none" stroke="{INK}"/>')
o.append(text(CX + 24, 34, "rotation axis"))
# leaders
o.append(f'<path d="M{CX + 118} {CY}L{CX + 134} 88M{CX - 74} {CY - 52}L{CX - 95} 78M{CX + 24} {CY + 25}'
         f'L{CX + 62} 292M{CX - S * A:.0f} {CY + 5}L{CX - 68} 292" stroke="{INK}" fill="none"/>')
o.append(text(CX + 145, 82, "ergosphere", MID))
o.append(text(CX - 100, 72, "horizon r₊", MID))
o.append(text(CX + 82, 307, "inner horizon r₋", MID))
o.append(text(CX - 82, 307, "ring singularity", MID))
o.append(text(CX, 338, "section through the axis", MID))
# right
o.append(f'<path d="M400 25V300H655M400 {ry(0):.0f}H655" fill="none" stroke="{INK}"/>')
for w in (-0.5, 0, 0.5):
    o.append(f'<path d="M400 {ry(w):.0f}h-4" stroke="{INK}"/>' + text(393, ry(w) + 4, f"{w:g}".replace("-", "−"), ' text-anchor="end"'))
for r in (0.5, 1, 1.5, 2, 2.5, 3):
    o.append(f'<path d="M{rx(r):.0f} 300v4" stroke="{INK}"/>' + text(rx(r), 318, f"{r:g}", MID))
rs = [RP + (3 - RP) * (i / 45) ** 2 for i in range(46)]
up = [(rx(r), ry(omega(r)[2])) for r in rs]
lo = [(rx(r), ry(omega(r)[0])) for r in rs]
o.append(f'<path d="M{"L".join(f"{x:.0f} {y:.0f}" for x, y in up + lo[::-1])}Z" fill="#e4ebf0"/>')
o.append(f'<path d="M400 {ry(0):.0f}H655" stroke="{INK}"/>')
o.append(path(up, BLUE) + path(lo, RED, "8 4"))
o.append(path([(rx(r), ry(omega(r)[1])) for r in rs], INK, "2 3"))
o.append(f'<path d="M{rx(RP):.1f} 58V300M{rx(1):.1f} 58V300" stroke="{INK}" stroke-dasharray="3 4"/>')
o.append(text(rx(RP) - 3, 50, "r₊", MID) + text(rx(1) + 8, 50, f'{it("r")}ₛ', MID))
o.append(text(rx(1.55), 98, "fastest, with the rotation", f' fill="{BLUE}"'))
o.append(text(rx(1.25), 270, "slowest, or against it", f' fill="{RED}"'))
o.append(text(rx(1.5), 166, "zero ang. momentum"))
o.append(text(400, 16, f'angular velocity Ω {it("r")}ₛ / {it("c")}, equator'))
o.append(text(527, 338, f'{it("r")} / {it("r")}<tspan font-size="10" dy="3">s</tspan>', MID))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
