"""Rankine-Hugoniot relations for an ideal gas with gamma = 1.4.

Left: pressure against specific volume, both relative to the gas ahead: the Hugoniot curve (all
states that a shock can reach), the isentrope through the same point, and the straight Rayleigh
line that selects the final state for a shock at Mach 2. Right: jumps of pressure, temperature
and density, and Mach number behind a normal shock, against the Mach number ahead.
Used by content/fluid-dynamics/compressible-flow/rankine-hugoniot-relations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
YB, YT, GAMMA = 262, 44, 1.4


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.2, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


def axes(x0, x1, px, py, xt, yt):
    s = f'<path d="M{x0} {YT}V{YB}H{x1}" stroke="{INK}"/>'
    for t in xt:
        s += f'<path d="M{px(t):.1f} {YB}v4" stroke="{INK}"/>' + text(px(t), YB + 18, f"{t:g}")
    for t in yt:
        s += f'<path d="M{x0 - 4} {py(t):.1f}h4" stroke="{INK}"/>' + text(x0 - 7, py(t) + 5, f"{t:g}", anchor="end")
    return s


def density(m):
    return (GAMMA + 1) * m * m / ((GAMMA - 1) * m * m + 2)


def pressure(m):
    return 1 + 2 * GAMMA / (GAMMA + 1) * (m * m - 1)


def mach_behind(m):
    return sqrt(((GAMMA - 1) * m * m + 2) / (2 * GAMMA * m * m - GAMMA + 1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']


# --- Left: pressure against specific volume ---
def ax(v):
    return 36 + v / 1.2 * 270


def ay(p):
    return YB - p / 8 * (YB - YT)


out.append(axes(36, 306, ax, ay, (0, .2, .4, .6, .8, 1), (0, 2, 4, 6, 8)))
v_min = (GAMMA - 1) / (GAMMA + 1)
out.append(f'<path d="M{ax(v_min):.1f} {YT}V{YB}" stroke="{INK}" stroke-dasharray="2 3"/>')
iso = [8 ** (i / 30) for i in range(31)]
out.append(poly([(ax(p ** (-1 / GAMMA)), ay(p)) for p in iso], GREEN, 2, "2 4"))
out.append(poly([(ax(1 / density(m)), ay(pressure(m))) for m in [1 + 1.6457 * i / 30 for i in range(31)]], RED, 2.6))
v2, p2 = 1 / density(2), pressure(2)
out.append(poly([(ax(1), ay(1)), (ax(v2), ay(p2))], BLUE, 2, "7 4"))
for v, p, n, dx, dy in ((1, 1, 1, 10, -6), (v2, p2, 2, 10, -4)):
    out.append(f'<circle cx="{ax(v):.1f}" cy="{ay(p):.1f}" r="4.5" fill="{INK}"/>' + text(ax(v) + dx, ay(p) + dy, n))
out.append(text(ax(.33), ay(6.9), "Hugoniot curve", RED, "start"))
out.append(text(ax(.68), ay(3.2), "Rayleigh line", BLUE, "start"))
out.append(text(ax(.21), ay(.5), "isentrope", GREEN, "start"))
out.append(poly([(ax(.3), ay(1.05)), (ax(.36), ay(4.05))], GREEN, 1))
out.append(text(171, 20, "p/p₁ against ρ₁/ρ"))
out.append(text(171, YB + 42, "specific volume ρ₁/ρ"))


# --- Right: jumps against Mach number ---
def bx(m):
    return 366 + (m - 1) / 4 * 280


def by(y):
    return YB - y / 8 * (YB - YT)


out.append(axes(366, 646, bx, by, (1, 2, 3, 4, 5), (0, 2, 4, 6, 8)))
ms = [1 + i / 10 for i in range(41)]
out.append(poly([(bx(m), by(pressure(m))) for m in [1 + 1.6457 * i / 16 for i in range(17)]], INK, 2))
out.append(poly([(bx(m), by(pressure(m) / density(m))) for m in ms], RED, 2.4, "7 4"))
out.append(poly([(bx(m), by(density(m))) for m in ms], BLUE, 2.4))
out.append(poly([(bx(m), by(mach_behind(m))) for m in ms], GREEN, 2.4, "2 4"))
out.append(f'<path d="M366 {by(6):.1f}H646" stroke="{BLUE}" stroke-dasharray="2 3"/>')
out.append(text(bx(2.72), by(7.2), "pressure p₂/p₁", INK, "start"))
out.append(text(bx(1.05), by(6) - 6, "limit of", BLUE, "start") + text(bx(1.05), by(6) + 15, "density", BLUE, "start"))
out.append(text(bx(3.45), by(4.75), "ρ₂/ρ₁", BLUE, "end") + text(bx(3.9), by(2.7), "T₂/T₁", RED, "start"))
out.append(text(bx(4), by(.95), "Mach number behind", GREEN))
out.append(text(506, 20, "Jumps across a normal shock"))
out.append(text(506, YB + 42, "Mach number ahead, M₁"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
