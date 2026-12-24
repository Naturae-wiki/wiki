"""Structure of two transistors, and the curves of a MOSFET and of a solar cell.

Top: cross-sections of an n-p-n bipolar transistor and of an n-channel MOSFET (not to scale).
Bottom left: drain current of an ideal long-channel MOSFET with mu_n = 0.03 m^2/(V s), W/L = 10 and
10 nm of SiO2 (relative permittivity 3.9). Bottom right: ideal solar cell with J0 = 6.28e-8 A/m^2
(the junction of the p-n junction page) and light-generated current 350 A/m^2, at 300 K.
Used by content/condensed-matter-physics/semiconductors/semiconductor-devices.md.

Run: python figures/condensed-matter-physics/semiconductors/transistors-and-solar-cell.py
"""
from math import expm1, log
from pathlib import Path

from scipy.constants import e, epsilon_0, k as kB
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
N_FILL, P_FILL, OX = "#e6cdc6", "#c3d3de", "#d9d3c4"
W, H = 700, 480
VT, J0, JL = kB * 300 / e, 6.28e-8, 350.0
KN = 0.03 * 10 * 3.9 * epsilon_0 / 10e-9            # mu C W / L in A/V^2


def drain(vds, vov):
    """Drain current in mA."""
    u = min(vds, vov)
    return 1e3 * KN * (vov * u - u * u / 2)


def cell(v):
    """Current density delivered by the cell in A/m^2."""
    return JL - J0 * expm1(v / VT)


def mx(v):
    return 60 + v / 2.5 * 260


def my(i):
    return 430 - i / 1.4 * 190


def sx(v):
    return 420 + v / 0.7 * 255


def sy(j):
    return 430 - j / 400 * 190


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def rect(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}"/>'


def sub(s, low):
    return f'{s}<tspan font-size="9" dy="3">{low}</tspan><tspan dy="-3">&#8203;</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Bipolar transistor ---
out.append(text(170, 18, "n-p-n bipolar transistor", extra=' font-weight="bold"'))
out.append(rect(40, 56, 90, 90, N_FILL) + rect(130, 56, 30, 90, P_FILL) + rect(160, 56, 140, 90, N_FILL))
out.append(text(85, 72, "n") + text(145, 72, "p") + text(230, 72, "n"))
out.append(text(85, 164, "emitter") + text(145, 164, "base") + text(230, 164, "collector"))
out.append(f'<path d="M70 84H268m-8 -4l8 4l-8 4M70 97H268m-8 -4l8 4l-8 4M70 110H268m-8 -4l8 4l-8 4" '
           f'fill="none" stroke="{RED}" stroke-width="1.8"/>')
out.append(f'<path d="M138 132H100" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="5 3"/>'
           f'<path d="M107 128l-7 4l7 4" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(text(182, 128, "electrons", RED, "start") + text(94, 136, "holes", BLUE, "end"))
out.append(text(130, 46, "forward", extra=' font-size="11"') + text(182, 46, "reverse", extra=' font-size="11"'))

# --- MOSFET ---
out.append(text(530, 18, "n-channel MOSFET", extra=' font-weight="bold"'))
out.append(rect(400, 92, 260, 68, P_FILL) + rect(414, 92, 66, 26, N_FILL) + rect(580, 92, 66, 26, N_FILL))
out.append(rect(472, 78, 116, 14, OX) + rect(472, 56, 116, 22, "#ffffff"))
out.append(f'<path d="M480 95.5H580" stroke="{RED}" stroke-width="5"/>')
out.append(text(530, 72, "gate") + text(530, 89, "oxide", extra=' font-size="10"'))
out.append(text(447, 84, "source") + text(613, 84, "drain") + text(447, 110, "n") + text(613, 110, "n"))
out.append(text(530, 114, "channel", RED) + text(530, 148, "p"))

# --- MOSFET output curves ---
t = "".join(f"M{mx(v):.1f} 430v4" for v in (0, 1, 2)) + "".join(f"M60 {my(i):.1f}h-4" for i in (0, 0.5, 1))
out.append(f'<path d="M60 222V430H324{t}" fill="none" stroke="{INK}"/>')
for vov, color, dash in ((0.5, BLUE, ' stroke-dasharray="2 3"'), (1.0, GREEN, ' stroke-dasharray="7 4"'), (1.5, RED, "")):
    pts = " ".join(f"{mx(vov * i / 12):.1f},{my(drain(vov * i / 12, vov)):.1f}" for i in range(13))
    out.append(f'<polyline points="{pts} {mx(2.5):.1f},{my(drain(2.5, vov)):.1f}" fill="none" stroke="{color}" '
               f'stroke-width="2.2"{dash}/>')
    out.append(text(mx(1.72), my(drain(2.5, vov)) - 7, sub("V", "ov") + f" = {vov:g} V", color, "start"))
pts = " ".join(f"{mx(v / 10):.1f},{my(drain(v / 10, v / 10)):.1f}" for v in range(0, 17))
out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-dasharray="1.5 2.5"/>')
out.append(text(mx(0.08), my(1.22), "linear", anchor="start") + text(mx(0.08), my(1.22) + 14, "region", anchor="start"))
for v in (0, 1, 2):
    out.append(text(mx(v), 447, v))
for i in (0, 0.5, 1):
    out.append(text(52, my(i) + 4, i, anchor="end"))
out.append(text(120, 468, "drain-source voltage " + sub("V", "DS") + " (V)", anchor="start"))
out.append(text(60, 212, "drain current " + sub("I", "D") + " (mA)", anchor="start"))

# --- Solar cell ---
voc = VT * log(JL / J0 + 1)
vm = brentq(lambda v: cell(v) - v * J0 / VT * (expm1(v / VT) + 1), 0.1, voc)
t = "".join(f"M{sx(v / 10):.1f} 430v4" for v in (0, 2, 4, 6)) + "".join(f"M420 {sy(j):.1f}h-4" for j in (0, 100, 200, 300))
out.append(f'<rect x="{sx(0):.1f}" y="{sy(cell(vm)):.1f}" width="{sx(vm) - sx(0):.1f}" height="{430 - sy(cell(vm)):.1f}" '
           f'fill="{GREEN}" fill-opacity="0.16" stroke="{GREEN}" stroke-dasharray="6 3"/>')
out.append(f'<path d="M420 222V430H682{t}" fill="none" stroke="{INK}"/>')
vs = [0, 0.3, 0.38, 0.42] + [0.44 + (voc - 0.44) * i / 24 for i in range(25)]
pts = " ".join(f"{sx(v):.1f},{sy(cell(v)):.1f}" for v in vs)
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
out.append(f'<circle cx="{sx(vm):.1f}" cy="{sy(cell(vm)):.1f}" r="4.5"/>')
out.append(text(sx(vm) - 14, sy(cell(vm)) + 30, "largest power", GREEN, "end"))
out.append(text(sx(vm) - 14, sy(cell(vm)) + 46, "167 W/m²", GREEN, "end"))
out.append(text(sx(0.2), sy(JL) - 8, sub("J", "L") + " = 350", RED, "start"))
out.append(text(sx(voc) + 6, 418, sub("V", "oc"), RED, "start"))
for v in (0, 2, 4, 6):
    out.append(text(sx(v / 10), 447, f"{v / 10:g}"))
for j in (0, 100, 200, 300):
    out.append(text(412, sy(j) + 4, j, anchor="end"))
out.append(text(550, 468, "voltage V (V)") + text(420, 212, "current density delivered (A/m²)", anchor="start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
