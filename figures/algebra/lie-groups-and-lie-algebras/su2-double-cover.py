"""SU(2) covers SO(3) twice: one turn of the rotation is half a turn of the SU(2) matrix.

For a rotation by the angle theta about a fixed axis, the SU(2) matrix is
U = cos(theta/2) - i sin(theta/2) n.sigma and the rotation matrix R has trace 1 + 2 cos(theta).
The plot follows half the trace of U, cos(theta/2), and (tr R - 1)/2 = cos(theta), for theta
from 0 to 4 pi: at 2 pi the rotation is back at the identity while U = -1.
Used by content/algebra/lie-groups-and-lie-algebras/su2-group.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/su2-double-cover.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 310
X0, X1 = 70, 630     # pixel columns of theta = 0 and theta = 4 pi
YT, YB = 60, 240     # pixel rows of +1 and -1
N = 56               # steps along the curves


def px(theta):
    return round(X0 + theta / (4 * pi) * (X1 - X0))


def py(v):
    return round((YT + YB) / 2 - v * (YB - YT) / 2)


def half_trace_u(theta):
    """Half the trace of the SU(2) matrix of a rotation by theta."""
    return cos(theta / 2)


def reduced_trace_r(theta):
    """(tr R - 1)/2 for the rotation matrix R of angle theta."""
    return cos(theta)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


thetas = [4 * pi * i / N for i in range(N + 1)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {YT - 8}V{YB + 8}M{X0} {py(0)}H{X1}"/>']
ticks = "".join(f"M{px(k * pi)} {py(0) - 4}v8" for k in range(1, 5))
ticks += "".join(f"M{X0} {py(v)}h-4" for v in (-1, 0, 1))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{px(2 * pi)} {YT}V{YB}" stroke-dasharray="2 4"/>')
pts_u = " ".join(f"{px(t)},{py(half_trace_u(t))}" for t in thetas)
pts_r = " ".join(f"{px(t)},{py(reduced_trace_r(t))}" for t in thetas)
out.append(f'<polyline points="{pts_u}" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<polyline points="{pts_r}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<path d="M96 16h30" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M370 16h30" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append("</g>")

# Markers where the rotation is the identity: theta = 0, 2 pi, 4 pi.
for k in (0, 2, 4):
    t = k * pi
    xu, yu = px(t), py(half_trace_u(t))
    out.append(f'<rect x="{xu - 5}" y="{yu - 5}" width="10" height="10" fill="{BLUE}"/>')
    out.append(f'<circle cx="{px(t)}" cy="{py(reduced_trace_r(t))}" r="4" fill="#fff" '
               f'stroke="{RED}" stroke-width="2"/>')

out.append(f'<text x="132" y="20">SU(2): ½ tr {it("U")} = cos({it("θ")}/2)</text>')
out.append(f'<text x="406" y="20">SO(3): (tr {it("R")} − 1)/2 = cos {it("θ")}</text>')
out.append(f'<text x="{px(2 * pi) + 10}" y="{YT - 12}" fill="{RED}">{it("R")} = 1</text>')
out.append(f'<text x="{px(2 * pi) + 10}" y="{YB + 16}" fill="{BLUE}">{it("U")} = −1</text>')
out.append(f'<text x="{X1 - 112}" y="{YT - 12}">{it("U")} = 1 and {it("R")} = 1</text>')
out.append('<g text-anchor="end">')
for v in (-1, 0, 1):
    out.append(f'<text x="{X0 - 8}" y="{py(v) + 4}">{str(v).replace("-", "−")}</text>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for k, lab in ((1, "π"), (2, "2π"), (3, "3π"), (4, "4π")):
    out.append(f'<text x="{px(k * pi) - (14 if k in (2, 4) else 0)}" y="{py(0) + 20}">{lab}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{H - 14}">rotation angle θ (radians)</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
