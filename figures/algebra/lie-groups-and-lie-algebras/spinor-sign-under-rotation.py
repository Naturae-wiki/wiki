"""A spin-up spinor rotated by an angle theta about the y axis, for theta from 0 to 4 pi.

The rotated spinor is U chi = (cos(theta/2), sin(theta/2)); both components are plotted, with the
z component of the spin vector, s_z = cos(theta), for comparison. The vector repeats every
2 pi, the spinor only every 4 pi: at theta = 2 pi it is (-1, 0), the sign flip of a full turn.
Used by content/algebra/lie-groups-and-lie-algebras/spinors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/spinor-sign-under-rotation.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
XL, XR = 70, 600            # pixel columns of theta = 0 and theta = 4 pi
YM, A = 128, 86             # pixel row of zero and pixels per unit


def px(t):
    return XL + t / (4 * pi) * (XR - XL)


def py(v):
    return YM - v * A


def curve(f, color, width, dash=""):
    pts = " ".join(f"{px(t):.0f},{py(f(t)):.0f}" for t in (i * 4 * pi / 160 for i in range(161)))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


CURVES = [(lambda t: cos(t / 2), RED, 2.5, "", "spinor, upper component cos(θ/2)"),
          (lambda t: sin(t / 2), BLUE, 2.5, "8 4", "spinor, lower component sin(θ/2)"),
          (lambda t: cos(t), INK, 1.5, "2 3", "spin vector, z component cos θ")]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{XL} {py(1.15):.0f}V{py(-1.15):.0f}M{XL} {YM}H{XR + 10}"/>')
ticks = "".join(f"M{px(k * pi):.0f} {YM}v5" for k in range(5))
ticks += "".join(f"M{XL} {py(v):.0f}h-5" for v in (-1, 0, 1))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{px(2 * pi):.0f} {py(1.1):.0f}V{py(-1.15):.0f}" stroke-dasharray="3 5" stroke-width="0.8"/>')
out.append("</g>")
for f, c, w, d, _ in CURVES:
    out.append(curve(f, c, w, d))
# markers: spinor upper component at 0, 2 pi, 4 pi
for k, v in ((0, 1), (2, -1), (4, 1)):
    assert abs(cos(k * pi / 2) - v) < 1e-12
    out.append(f'<circle cx="{px(k * pi):.0f}" cy="{py(v):.0f}" r="5" fill="{RED}"/>')
out.append('<g text-anchor="middle">')
for k, lab in enumerate(["0", "π", "2π", "3π", "4π"]):
    out.append(f'<text x="{px(k * pi):.0f}" y="{YM + 19}">{lab}</text>')
out.append("</g>")
out.append(f'<text x="{XR + 14}" y="{YM + 4}" font-style="italic">θ</text>')
for v in (-1, 0, 1):
    out.append(f'<text x="{XL - 9}" y="{py(v) + 4:.0f}" text-anchor="end">{str(v).replace("-", "−")}</text>')
out.append(f'<text x="{px(2 * pi) - 10:.0f}" y="{py(-1) + 20:.0f}" text-anchor="end">full turn: spinor = (−1, 0)</text>')
for k, (f, c, w, d, label) in enumerate(CURVES):
    y = H - 46 + k * 16
    style = f' stroke-dasharray="{d}"' if d else ""
    out.append(f'<path d="M{XL + 10} {y - 4}h34" stroke="{c}" stroke-width="{w}"{style}/>')
    out.append(f'<text x="{XL + 52}" y="{y}">{label}</text>')
out.append(f'<text x="{XL - 50}" y="18">rotation by θ about the {it("y")} axis, starting from spin up along {it("z")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
