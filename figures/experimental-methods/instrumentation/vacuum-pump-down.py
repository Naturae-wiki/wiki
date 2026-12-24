"""Pump-down of the 100-litre chamber of the worked example, on a logarithmic pressure axis.

Model: V dp/dt = -S p + Q. A rotary pump (S = 5 L/s) takes the chamber from atmosphere to 10 Pa;
then a turbomolecular pump with effective speed S_eff = 196 L/s takes over. With a constant gas
load Q = 1e-6 Pa m^3/s the pressure levels off at Q / S_eff (solid curve); with no gas load it
would keep falling exponentially (dashed curve). The ranges of a few gauges are shown on the right.
Used by content/experimental-methods/instrumentation/vacuum-technology.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/instrumentation/vacuum-pump-down.py
"""
from math import exp, log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
X0, X1, Y0, Y1 = 70, 470, 280, 30   # plot box: left, right, bottom, top pixels
T_MAX = 240.0                       # seconds
LOG_MIN, LOG_MAX = -8, 5            # pressure axis from 1e-8 Pa to 1e5 Pa

V = 0.100                           # chamber volume, m^3
S_ROUGH = 5e-3                      # rotary pump speed, m^3/s
P0, P_SWITCH = 1.0e5, 10.0          # start pressure and crossover pressure, Pa
Q = 1e-6                            # gas load, Pa m^3/s
v_mean = sqrt(8 * 8.314 * 293.15 / (pi * 0.029))          # mean speed of air molecules, m/s
C_APERTURE = 0.25 * pi * 0.10 ** 2 / 4 * v_mean           # 10 cm opening, m^3/s
S_EFF = 1 / (1 / 0.250 + 1 / C_APERTURE)                  # 250 L/s pump behind the opening
T_SWITCH = V / S_ROUGH * log(P0 / P_SWITCH)               # end of roughing, s


def pressure(t, gas_load):
    """Chamber pressure at time t, in Pa, with or without the constant gas load."""
    if t <= T_SWITCH:
        return P0 * exp(-S_ROUGH * t / V)
    p_ult = Q / S_EFF if gas_load else 0.0
    return p_ult + (P_SWITCH - p_ult) * exp(-S_EFF * (t - T_SWITCH) / V)


def px(t):
    return round(X0 + t / T_MAX * (X1 - X0))


def py(p):
    lp = max(log10(p), LOG_MIN) if p > 0 else LOG_MIN
    return round(Y0 - (lp - LOG_MIN) / (LOG_MAX - LOG_MIN) * (Y0 - Y1))


def curve(gas_load):
    pts, t = [], 0.0
    while t <= T_MAX:
        if pressure(t, gas_load) < 10.0 ** LOG_MIN:   # stop at the bottom of the axis
            break
        pts.append(f"{px(t)},{py(pressure(t, gas_load))}")
        t += 0.25 if T_SWITCH <= t <= T_SWITCH + 12 else 2.0
    return " ".join(dict.fromkeys(pts))   # drop repeated pixels, keep order


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}" stroke="{INK}" fill="none"/>']
for k in range(LOG_MIN, LOG_MAX + 1, 1):
    y = py(10.0 ** k)
    out.append(f'<path d="M{X0} {y}h-5" stroke="{INK}"/>')
    if k % 2 == 1 or k == LOG_MAX:
        out.append(f'<text x="{X0 - 8}" y="{y + 4}" text-anchor="end">10'
                   f'<tspan dy="-5" font-size="9">{k}</tspan></text>')
for t in range(0, int(T_MAX) + 1, 60):
    out.append(f'<path d="M{px(t)} {Y0}v5" stroke="{INK}"/>'
               f'<text x="{px(t)}" y="{Y0 + 18}" text-anchor="middle">{t}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}" text-anchor="middle">time (s)</text>')
out.append(f'<text x="18" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
           f'transform="rotate(-90 18 {(Y0 + Y1) // 2})">pressure (Pa)</text>')

# Ultimate pressure level and the two model curves.
yu = py(Q / S_EFF)
out.append(f'<path d="M{X0} {yu}H{X1}" stroke="{OCHRE}" stroke-dasharray="2 3"/>')
out.append(f'<text x="{X0 + 40}" y="{yu - 6}" fill="{OCHRE}">'
           f'Q / S = {Q / S_EFF:.1e} Pa</text>')
out.append(f'<polyline points="{curve(False)}" fill="none" stroke="{BLUE}" stroke-width="2" '
           f'stroke-dasharray="7 4"/>')
out.append(f'<polyline points="{curve(True)}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<circle cx="{px(T_SWITCH)}" cy="{py(P_SWITCH)}" r="4" fill="{INK}"/>')
out.append(f'<text x="{px(T_SWITCH) - 8}" y="{py(P_SWITCH) + 20}" text-anchor="end">'
           f'turbo pump on, {T_SWITCH:.0f} s</text>')
out.append(f'<text x="{px(60)}" y="{py(3e3) + 30}" text-anchor="middle" fill="{RED}">'
           f'rotary pump, 5 L/s</text>')
out.append(f'<text x="{px(T_SWITCH) + 10}" y="{py(1e-7) + 4}" fill="{BLUE}">no gas load</text>')

# Gauge ranges, Pa (rounded from the ranges quoted in the page).
GAUGES = [("capacitance", 1e5, 1e-2, GREEN, ""), ("Pirani", 1e3, 1e-1, BLUE, "6 3"),
          ("hot-cathode ion", 1e-1, 1e-8, RED, "2 3")]
for i, (name, hi, lo, col, dash) in enumerate(GAUGES):
    x = 500 + 52 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {py(hi)}V{py(lo)}" stroke="{col}" stroke-width="6"{d}/>')
    out.append(f'<text x="{x + 8}" y="{py(hi) + 4}" font-size="11" transform="rotate(90 {x + 8} '
               f'{py(hi) + 4})">{name}</text>')
out.append(f'<text x="552" y="{Y0 + 18}" text-anchor="middle">gauges</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
