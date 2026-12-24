"""Free Langevin particle: velocity record and mean squared displacement.

Units: time in tau = m/gamma, velocity in v_th = sqrt(k_B T/m), length in v_th tau.
Left: one simulated velocity component with the band +-v_th. Right: mean squared displacement,
2 (t - 1 + exp(-t)), its two limits t^2 and 2 t, and the average over 4000 simulated particles.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-velocity-and-msd.py
"""
from math import exp, log10, sqrt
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


rng = np.random.default_rng(5)


def kick(v, dt):
    """Exact update of the velocity over a time dt."""
    return v * exp(-dt) + sqrt(1 - exp(-2 * dt)) * rng.normal(size=np.shape(v))


out = []
Y0, Y1 = 250, 28
# --- Left: velocity record ---
X0, X1, TM, VM = 50, 310, 20, 3.2


def px(t):
    return X0 + t / TM * (X1 - X0)


def py(v):
    return (Y0 + Y1) / 2 - v / VM * (Y0 - Y1) / 2


out.append(f'<rect x="{X0}" y="{py(1):.1f}" width="{X1 - X0}" height="{py(-1) - py(1):.1f}" '
           f'fill="#e9e4dc"/>')
v, rec = rng.normal(), []
for i in range(401):
    rec.append((px(i * TM / 400), py(v)))
    v = kick(v, TM / 400)
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}M{X0} {py(0):.1f}H{X1}" fill="none" stroke="{INK}"/>')
out.append(line(rec, BLUE, 1.2))
for t in range(0, 21, 5):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/>{text(px(t), Y0 + 17, t)}')
for u in range(-3, 4):
    out.append(f'<path d="M{X0} {py(u):.1f}h-4" stroke="{INK}"/>')
    out.append(text(X0 - 7, py(u) + 4, str(u).replace("-", "−"), "end"))
out.append(text((X0 + X1) / 2, Y0 + 38, "time t / τ"))
out.append(vtext(16, (Y0 + Y1) / 2, "velocity / thermal speed"))
out.append(text((X0 + X1) / 2, 18, "shaded band: one standard deviation", size=11))

# --- Right: mean squared displacement, log-log, t from 0.1 to 100 ---
X0, X1 = 394, 646
LO, HI = -2.3, 2.7


def qx(t):
    return X0 + (log10(t) + 1) / 3 * (X1 - X0)


def qy(m):
    return Y0 - (log10(m) - LO) / (HI - LO) * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{qx(1):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1 3"/>')
out.append(line([(qx(0.1), qy(0.01)), (qx(10), qy(100))], RED, 1.6, "7 4"))
out.append(line([(qx(0.1), qy(0.2)), (qx(100), qy(200))], GREEN, 1.6, "2 4"))
ts = [10 ** (-1 + 3 * i / 60) for i in range(61)]
out.append(line([(qx(t), qy(2 * (t - 1 + exp(-t)))) for t in ts], INK, 2))
v = rng.normal(size=4000)
x, t, marks = np.zeros(4000), 0.0, [0.1, 0.3, 1, 3, 10, 30, 100]
while marks:
    dt = 0.02
    w = kick(v, dt)
    x, v, t = x + (v + w) / 2 * dt, w, t + dt
    if t > marks[0] - dt / 2:
        marks.pop(0)
        out.append(f'<circle cx="{qx(t):.1f}" cy="{qy(np.mean(x * x)):.1f}" r="4" fill="#fff" '
                   f'stroke="{BLUE}" stroke-width="2"/>')
for n in range(-1, 3):
    lab = {-1: "0.1", 0: "1", 1: "10", 2: "100"}[n]
    out.append(f'<path d="M{qx(10.0 ** n):.1f} {Y0}v4" stroke="{INK}"/>{text(qx(10.0 ** n), Y0 + 17, lab)}')
for n in range(-2, 3):
    lab = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}[n]
    out.append(f'<path d="M{X0} {qy(10.0 ** n):.1f}h-4" stroke="{INK}"/>{text(X0 - 7, qy(10.0 ** n) + 4, lab, "end")}')
out.append(text((X0 + X1) / 2, Y0 + 38, "time t / τ"))
out.append(vtext(350, (Y0 + Y1) / 2, "mean squared displacement, scaled"))
out.append(text(qx(2.6), 50, "ballistic, t²", "end", RED, bg=88))
out.append(text(qx(0.85), qy(3.2), "diffusive, 2t", "end", GREEN))
out.append(line([(520, 197), (544, 197)], INK, 2) + text(550, 201, "exact", "start"))
out.append(f'<circle cx="532" cy="217" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
           + text(550, 221, "simulated", "start"))
save(out)
