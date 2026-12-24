"""Two solutions of a master equation.

Left: excited-state probability of a two-level system (downward rate 1.0e6 per second, upward rate
from detailed balance for a gap of 0.050 eV at 300 K), started in either level, with the fraction
found among 200 simulated systems. Right: symmetric hopping on a line, rate w to each neighbour,
exact P_n = exp(-2wt) I_n(2wt) at wt = 2.5, and the Gaussian solution of the diffusion equation.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/master-equation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/master-equation-relaxation.py
"""
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.special import ive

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


DOWN = 1.0                                       # per microsecond
UP = DOWN * exp(-0.050 / (8.617333e-5 * 300))    # detailed balance
P_EQ = UP / (UP + DOWN)

out = []
Y0, Y1 = 250, 28
# --- Left: relaxation of the excited-state probability ---
X0, X1, TM = 50, 312, 5


def px(t):
    return X0 + t / TM * (X1 - X0)


def py(p):
    return Y0 - p * (Y0 - Y1)


out.append(line([(X0, py(P_EQ)), (X1, py(P_EQ))], INK, 1, "2 3"))
rng = np.random.default_rng(11)
for p0, color, dash in ((1.0, RED, ""), (0.0, BLUE, "7 4")):
    state, dt, pts = np.full(200, p0), 0.01, []
    for i in range(501):
        if i % 4 == 0:
            pts.append((px(i * dt), py(state.mean())))
        hop = rng.random(200) < np.where(state == 1, 1 - exp(-DOWN * dt), 1 - exp(-UP * dt))
        state = np.where(hop, 1 - state, state)
    out.append(line(pts, color, 0.9))
    out.append(line([(px(t), py(P_EQ + (p0 - P_EQ) * exp(-(UP + DOWN) * t)))
                     for t in np.linspace(0, TM, 61)], color, 2.2, dash))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for t in range(6):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/>{text(px(t), Y0 + 17, t)}')
for p in (0, 0.2, 0.4, 0.6, 0.8, 1):
    out.append(f'<path d="M{X0} {py(p):.1f}h-4" stroke="{INK}"/>{text(X0 - 7, py(p) + 4, f"{p:g}", "end")}')
out.append(text((X0 + X1) / 2, Y0 + 38, "time t / μs"))
out.append(vtext(14, (Y0 + Y1) / 2, "excited-state probability P₂"))
out.append(line([(130, 50), (158, 50)], RED, 2.2) + text(164, 54, "start in level 2", "start"))
out.append(line([(130, 70), (158, 70)], BLUE, 2.2, "7 4") + text(164, 74, "start in level 1", "start"))
out.append(line([(130, 90), (158, 90)], INK, 1, "2 3") + text(164, 94, f"equilibrium, {P_EQ:.3f}", "start"))
out.append(line([(130, 110), (138, 107), (145, 112), (151, 108), (158, 110)], INK, 0.9)
           + text(164, 114, "200 systems", "start"))

# --- Right: hopping on a line ---
X0, X1, NM, WT, PM = 404, 646, 7, 2.5, 0.2


def qx(n):
    return X0 + (n + NM + 0.7) / (2 * NM + 1.4) * (X1 - X0)


def qy(p):
    return Y0 - p / PM * (Y0 - Y1)


for n in range(-NM, NM + 1):
    p = ive(abs(n), 2 * WT)      # exp(-2wt) I_n(2wt)
    out.append(f'<rect x="{qx(n) - 5:.1f}" y="{qy(p):.1f}" width="10" height="{Y0 - qy(p):.1f}" '
               f'fill="#c9d6df" stroke="{BLUE}"/>')
out.append(line([(qx(n), qy(exp(-n * n / (4 * WT)) / sqrt(4 * pi * WT)))
                 for n in np.linspace(-NM - 0.6, NM + 0.6, 71)], RED, 2, "7 4"))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for n in range(-6, 7, 2):
    out.append(f'<path d="M{qx(n):.1f} {Y0}v4" stroke="{INK}"/>{text(qx(n), Y0 + 17, str(n).replace("-", "−"))}')
for p in (0, 0.05, 0.1, 0.15, 0.2):
    out.append(f'<path d="M{X0} {qy(p):.1f}h-4" stroke="{INK}"/>{text(X0 - 7, qy(p) + 4, f"{p:g}", "end")}')
out.append(text((X0 + X1) / 2, Y0 + 38, "site n"))
out.append(vtext(356, (Y0 + Y1) / 2, "probability at wt = 2.5"))
out.append(f'<rect x="416" y="17" width="14" height="10" fill="#c9d6df" stroke="{BLUE}"/>'
           + text(436, 26, "master equation", "start"))
out.append(line([(546, 22), (572, 22)], RED, 2, "7 4") + text(578, 26, "diffusion", "start"))
save(out)
