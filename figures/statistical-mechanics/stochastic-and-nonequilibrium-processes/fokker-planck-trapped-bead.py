"""Relaxation of a Brownian bead in a harmonic trap (Ornstein-Uhlenbeck process).

Trap stiffness 1.0e-5 N/m, k_B T at 298 K, bead released at 60 nm; time in tau_r = gamma/kappa.
Left: exact solution of the Fokker-Planck equation at four times. Right: mean and one standard
deviation from the same solution, with three simulated Langevin trajectories.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/fokker-planck-equation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/fokker-planck-trapped-bead.py
"""
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">&#8203;</tspan>'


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


X_START, S_EQ = 60.0, 20.29  # nm: release point and sqrt(k_B T / kappa)


def mean(t):
    return X_START * exp(-t)


def width(t):
    return S_EQ * sqrt(1 - exp(-2 * t))


out = []
Y0, Y1 = 250, 28
# --- Left: densities ---
X0, X1, LO, HI, PM = 56, 320, -70, 90, 0.052


def px(x):
    return X0 + (x - LO) / (HI - LO) * (X1 - X0)


def py(p):
    return Y0 - p / PM * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for x in range(-50, 91, 25):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>')
    out.append(text(px(x), Y0 + 17, str(x).replace("-", "−")))
for p in range(0, 6):
    out.append(f'<path d="M{X0} {py(p / 100):.1f}h-4" stroke="{INK}"/>')
    out.append(text(X0 - 7, py(p / 100) + 4, f"{p / 100:g}", "end"))
curves = [(0.1, RED, "", "0.1"), (0.5, BLUE, "7 4", "0.5"), (1, GREEN, "2 4", "1"), (20, INK, "9 3 2 3", "∞")]
for n, (t, color, dash, lab) in enumerate(curves):
    m, s = mean(t), width(t)
    out.append(line([(px(x), py(exp(-(x - m) ** 2 / (2 * s * s)) / (s * sqrt(2 * pi))))
                     for x in np.linspace(LO, HI, 71)], color, 2, dash))
    y = 40 + 19 * n
    out.append(line([(68, y), (100, y)], color, 2, dash))
    out.append(text(106, y + 4, f"t = {lab}" + ("" if lab == "∞" else f" τ{sub('r')}"), "start"))
out.append(text((X0 + X1) / 2, Y0 + 38, "position x / nm"))
out.append(vtext(14, (Y0 + Y1) / 2, "probability density P / nm⁻¹"))

# --- Right: mean, standard deviation, trajectories ---
X0, X1, TM, LO, HI = 404, 646, 5, -65, 125


def qx(t):
    return X0 + t / TM * (X1 - X0)


def qy(x):
    return Y0 - (x - LO) / (HI - LO) * (Y0 - Y1)


grid = np.linspace(0, TM, 51)
band = [(qx(t), qy(mean(t) + width(t))) for t in grid]
band += [(qx(t), qy(mean(t) - width(t))) for t in grid[::-1]]
out.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in band) + '" fill="#e3ddd3"/>')
rng = np.random.default_rng(3)
dt = TM / 125
for color, dash in ((RED, ""), (BLUE, "5 2"), (GREEN, "2 2")):
    x, pts = X_START, []
    for i in range(126):
        pts.append((qx(i * dt), qy(x)))
        x = x * exp(-dt) + S_EQ * sqrt(1 - exp(-2 * dt)) * rng.normal()
    out.append(line(pts, color, 1, dash))
out.append(line([(qx(t), qy(mean(t))) for t in grid], INK, 2.4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for t in range(6):
    out.append(f'<path d="M{qx(t):.1f} {Y0}v4" stroke="{INK}"/>{text(qx(t), Y0 + 17, t)}')
for x in range(-50, 101, 25):
    out.append(f'<path d="M{X0} {qy(x):.1f}h-4" stroke="{INK}"/>')
    out.append(text(X0 - 7, qy(x) + 4, str(x).replace("-", "−"), "end"))
out.append(text((X0 + X1) / 2, Y0 + 38, "time in relaxation times"))
out.append(vtext(362, (Y0 + Y1) / 2, "position x / nm"))
out.append(line([(480, 42), (506, 42)], INK, 2.4) + text(512, 46, "mean", "start"))
out.append(f'<rect x="480" y="55" width="26" height="12" fill="#e3ddd3"/>'
           + text(512, 65, "mean ± std. dev.", "start"))
out.append(line([(480, 80), (506, 80)], RED, 1) + text(512, 84, "single beads", "start"))
save(out)
