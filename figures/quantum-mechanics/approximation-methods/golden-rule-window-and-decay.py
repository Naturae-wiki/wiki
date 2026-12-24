"""Where Fermi's golden rule comes from and how long it holds.

Left: first-order probability P = (|V|/hbar)^2 [sin(w t/2)/(w/2)]^2 for reaching one final state,
against its energy offset E_f - E_i = hbar w, at a time t and at 2t. The peak grows as t^2, the
width shrinks as 1/t, so the area grows as t.
Right: survival probability of a state at 1 eV coupled by V = 1 meV to each standing wave of an
electron in a wire 1 um long, from exact diagonalization of the (discrete) Hamiltonian, against
the first-order line 1 - Gamma t and exp(-Gamma t).
Used by content/quantum-mechanics/approximation-methods/fermis-golden-rule.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/approximation-methods/golden-rule-window-and-decay.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import e, hbar, m_e

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1 = 740, 320, 255, 45
LENGTH, E_I, V = 1e-6, 1.0, 1e-3          # m, eV, eV


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(xs, ys, colour, dash="", width=2):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']

# --- Left: x = (E_f - E_i) t / h, probability in units of (V t / hbar)^2 ---
XL, WL = 40, 290
u = np.linspace(-2.5, 2.5, 161)
px = XL + (u + 2.5) / 5 * WL
sy = (Y0 - Y1) / 4.2
one, two = np.sinc(u) ** 2, 4 * np.sinc(2 * u) ** 2
out.append(line(px, Y0 - sy * two, RED))
out.append(line(px, Y0 - sy * one, BLUE, "6 4"))
out.append(f'<path d="M{XL} {Y1 - 10}V{Y0}H{XL + WL}'
           + "".join(f"M{XL + (k + 2.5) / 5 * WL:.1f} {Y0}v5" for k in range(-2, 3))
           + "".join(f"M{XL} {Y0 - sy * k:.1f}h-5" for k in (1, 4)) + f'" fill="none" stroke="{INK}"/>')
for k in range(-2, 3):
    lab = "0" if k == 0 else f"{'−' if k < 0 else ''}{'' if abs(k) == 1 else abs(k)}h/t"
    out.append(text(XL + (k + 2.5) / 5 * WL, Y0 + 19, lab))
out.append(text(XL - 9, Y0 - sy + 4, "1", anchor="end") + text(XL - 9, Y0 - 4 * sy + 4, "4", anchor="end"))
out.append(text(XL + WL / 2, Y0 + 42, "energy offset ħω of the final state"))
out.append(text(XL + WL / 2, 20, "P of one final state, in units of (|V|t/ħ)²", size=13))
xc = XL + WL / 2
out.append(text(xc + 28, Y0 - 3.1 * sy, "at time 2t (solid)", RED, "start"))
out.append(text(xc + 48, Y0 - 0.85 * sy, "at time t (dashed)", BLUE, "start"))

# --- Right: exact survival probability ---
XR, WR, TMAX = 420, 290, 400.0
n = np.arange(1, 2000)
levels = (hbar * np.pi * n / LENGTH) ** 2 / (2 * m_e) / e
ham = np.diag(np.r_[E_I, levels])
ham[0, 1:] = ham[1:, 0] = V
w, vec = np.linalg.eigh(ham)
weight = vec[0] ** 2
v = np.sqrt(2 * E_I * e / m_e)
gamma = 2 * np.pi / hbar * (V * e) ** 2 * LENGTH / (np.pi * hbar * v)


def survive(t_fs):
    return abs(np.sum(weight * np.exp(-1j * w * e * t_fs * 1e-15 / hbar))) ** 2


def rx(t):
    return XR + t / TMAX * WR


def ry(p):
    return Y0 - p * (Y0 - Y1)


ts = np.linspace(0, TMAX, 81)
out.append(line(rx(ts), ry(np.array([survive(t) for t in ts])), RED, width=2.2))
dots = np.arange(20, 400, 40)
for t in dots:
    out.append(f'<circle cx="{rx(t):.1f}" cy="{ry(np.exp(-gamma * t * 1e-15)):.1f}" r="4" fill="white" stroke="{INK}"/>')
tau = 1e15 / gamma
out.append(line([rx(0), rx(tau)], [ry(1), ry(0)], BLUE, "6 4"))
out.append(f'<path d="M{XR} {Y1 - 10}V{Y0}H{XR + WR}' + "".join(f"M{rx(t):.1f} {Y0}v5" for t in range(0, 401, 100))
           + "".join(f"M{XR} {ry(p):.1f}h-5" for p in (0, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
for t in range(0, 401, 100):
    out.append(text(rx(t), Y0 + 19, t))
for p in (0, 0.5, 1):
    out.append(text(XR - 9, ry(p) + 4, p, anchor="end"))
out.append(text(XR + WR / 2, Y0 + 42, "time (fs)"))
out.append(text(XR + WR / 2, 20, "probability of still being in the initial state", size=13))
out.append(text(rx(150), ry(0.72), "exact, 1 µm wire (solid)", RED, "start"))
out.append(text(rx(150), ry(0.62), "exp(−Γt) (circles)", INK, "start"))
out.append(text(rx(150), ry(0.52), "1 − Γt (dashed)", BLUE, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
