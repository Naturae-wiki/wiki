"""Step response of a first-order sensor: two thermometers plunged from 20 C into water at 80 C.

The reading follows T(t) = T_bath + (T_start - T_bath) exp(-t / tau), for a fast probe
(tau = 2 s) and a slow one (tau = 8 s). Markers show where each reaches 63.2 % of the step
(t = tau) and 99 % of it (t = 4.6 tau).
Used by content/experimental-methods/instrumentation/sensors-and-transducers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/instrumentation/sensor-step-response.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 320
X0, X1, Y0, Y1 = 70, 590, 270, 30
T_MAX, TEMP_MIN, TEMP_MAX = 40.0, 10.0, 90.0
T_START, T_BATH = 20.0, 80.0
# Probes: time constant in s, label, colour, dash pattern.
PROBES = [(2.0, "fast probe, \u03c4 = 2 s", RED, ""), (8.0, "slow probe, \u03c4 = 8 s", BLUE, "8 4")]


def reading(t, tau):
    """Thermometer reading in degrees Celsius at time t after the plunge."""
    return T_BATH + (T_START - T_BATH) * exp(-t / tau)


def px(t):
    return round(X0 + t / T_MAX * (X1 - X0))


def py(temp):
    return round(Y0 - (temp - TEMP_MIN) / (TEMP_MAX - TEMP_MIN) * (Y0 - Y1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}" stroke="{INK}" fill="none"/>']
for temp in range(20, 91, 20):
    out.append(f'<path d="M{X0} {py(temp)}h-5" stroke="{INK}"/>'
               f'<text x="{X0 - 9}" y="{py(temp) + 4}" text-anchor="end">{temp}</text>')
for t in range(0, int(T_MAX) + 1, 10):
    out.append(f'<path d="M{px(t)} {Y0}v5" stroke="{INK}"/>'
               f'<text x="{px(t)}" y="{Y0 + 18}" text-anchor="middle">{t}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}" text-anchor="middle">'
           f'time after the plunge (s)</text>')
out.append(f'<text x="20" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
           f'transform="rotate(-90 20 {(Y0 + Y1) // 2})">reading (\u00b0C)</text>')

# True temperature: the step itself, and the 63.2 % level.
out.append(f'<path d="M{X0} {py(T_START)}H{px(0)}V{py(T_BATH)}H{X1}" stroke="{INK}" '
           f'stroke-dasharray="2 3" fill="none"/>')
out.append(f'<text x="{X1}" y="{py(T_BATH) - 8}" text-anchor="end">water temperature</text>')
level = T_START + (1 - exp(-1)) * (T_BATH - T_START)
out.append(f'<path d="M{X0} {py(level)}H{X1}" stroke="{OCHRE}" stroke-dasharray="6 3"/>')
out.append(f'<text x="{X1}" y="{py(level) + 16}" text-anchor="end" fill="{OCHRE}">'
           f'63.2 % of the step, {level:.1f} \u00b0C</text>')

for i, (tau, name, col, dash) in enumerate(PROBES):
    pts = " ".join(f"{px(k * 0.25)},{py(reading(k * 0.25, tau))}" for k in range(int(T_MAX * 4) + 1))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{d}/>')
    out.append(f'<circle cx="{px(tau)}" cy="{py(reading(tau, tau))}" r="5" fill="{col}"/>')
    t99 = tau * log(100)
    if t99 <= T_MAX:
        x, y = px(t99), py(reading(t99, tau))
        out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{col}"/>')
    yl = Y0 - 96 + 20 * i   # legend row
    out.append(f'<path d="M{X0 + 318} {yl - 4}h20" stroke="{col}" stroke-width="2.5"{d}/>'
               f'<text x="{X0 + 342}" y="{yl}" fill="{col}">{name}</text>')
out.append(f'<circle cx="{X0 + 330}" cy="{Y0 - 40}" r="5" fill="{INK}"/>'
           f'<text x="{X0 + 342}" y="{Y0 - 36}">t = \u03c4 (63.2 %)</text>')
out.append(f'<rect x="{X0 + 326}" y="{Y0 - 24}" width="8" height="8" fill="{INK}"/>'
           f'<text x="{X0 + 342}" y="{Y0 - 16}">t = 4.6 \u03c4 (99 %)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
