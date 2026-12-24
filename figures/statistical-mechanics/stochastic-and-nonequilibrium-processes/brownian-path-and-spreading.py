"""Brownian motion of a bead of radius 0.50 um in water at 298 K (D = 0.491 um^2/s).

Left: a simulated path in the plane, 300 steps of 0.1 s, with the root-mean-square distance
sqrt(4 D t) after 30 s. Right: the Gaussian probability density of one coordinate after 1, 4 and 16 s.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-path-and-spreading.py
"""
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310


def text(x, y, s, anchor="middle", color=INK, size=12, bg=0):
    """Label; bg > 0 puts a white rectangle of that width behind it."""
    out = ""
    if bg:
        left = {"middle": x - bg / 2, "start": x - 3, "end": x - bg + 3}[anchor]
        out = f'<rect x="{left:.1f}" y="{y - size:.1f}" width="{bg}" height="{size + 4}" fill="#fff"/>'
    return out + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
                  f'font-size="{size}">{s}</text>')


def vtext(x, y, s):
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def save(out):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
            f'height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


D = 0.4907                  # um^2/s, from k_B T / (6 pi eta a)
STEPS, DT = 300, 0.1        # path on the left
rng = np.random.default_rng(44)
path = np.vstack([[0, 0], np.cumsum(rng.normal(0, sqrt(2 * D * DT), (STEPS, 2)), axis=0)])

out = []
# --- Left: path in the plane, equal scales on both axes ---
CX, CY, S = 160, 148, 11.5  # pixel of the origin, pixels per um
R = sqrt(4 * D * STEPS * DT)
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R * S:.1f}" fill="none" stroke="{RED}" '
           f'stroke-width="1.5" stroke-dasharray="6 4"/>')
pts = [(CX + S * x, CY - S * y) for x, y in path]
out.append(line(pts, BLUE, 1.1))
out.append(f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="{INK}"/>')
ex, ey = pts[-1]
out.append(f'<rect x="{ex - 4.5:.1f}" y="{ey - 4.5:.1f}" width="9" height="9" fill="{INK}"/>')
out.append(text(CX, CY + R * S + 17, f"rms distance after 30 s: {R:.1f} μm", color=RED))
out.append(f'<path d="M30 285h{5 * S}M30 281v8M{30 + 5 * S} 281v8" stroke="{INK}" fill="none"/>')
out.append(text(36 + 5 * S, 289, "5 μm", "start"))
out.append(f'<circle cx="190" cy="285" r="4.5"/>{text(199, 289, "start", "start")}')
out.append(f'<rect x="243" y="280.5" width="9" height="9"/>{text(257, 289, "end", "start")}')

# --- Right: spreading density ---
X0, X1, Y0, Y1, XM, PM = 382, 646, 250, 28, 9.0, 0.45


def px(x):
    return X0 + (x + XM) / (2 * XM) * (X1 - X0)


def py(p):
    return Y0 - p / PM * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for x in range(-8, 9, 4):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>')
    out.append(text(px(x), Y0 + 17, str(x).replace("-", "−")))
for p in (0, 0.1, 0.2, 0.3, 0.4):
    out.append(f'<path d="M{X0} {py(p):.1f}h-4" stroke="{INK}"/>')
    out.append(text(X0 - 7, py(p) + 4, f"{p:g}", "end"))
for n, (t, color, dash) in enumerate([(1, RED, ""), (4, BLUE, "7 4"), (16, GREEN, "2 4")]):
    s = sqrt(2 * D * t)
    out.append(line([(px(x), py(exp(-x * x / (2 * s * s)) / (s * sqrt(2 * pi))))
                     for x in np.linspace(-XM, XM, 91)], color, 2, dash))
    y = 46 + 19 * n
    out.append(line([(536, y), (562, y)], color, 2, dash))
    out.append(text(568, y + 4, f"t = {t} s", "start"))
out.append(text((X0 + X1) / 2, Y0 + 38, "displacement x / μm"))
out.append(vtext(340, (Y0 + Y1) / 2, "probability density P / μm⁻¹"))
save(out)
