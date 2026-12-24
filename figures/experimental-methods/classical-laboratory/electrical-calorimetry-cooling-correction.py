"""Electrical calorimetry with a heat-loss (cooling) correction.

A calorimeter of total heat capacity C = 881.8 J/K (0.200 kg of water and a 45 J/K can) starts at
room temperature, 20 C, and is heated electrically with P = 12.0 W for 600 s, then left to cool.
It loses heat by Newton's law of cooling, dT/dt = P/C - k (T - T_room), with k = 1/4000 per second.
(a) Temperature against time: the simulated reading, and the no-loss line P t / C; the gap at
600 s is the cooling correction k times the area under T - T_room.
(b) After the heater is switched off, ln(T - T_room) falls on a straight line of slope -k.
Used by content/experimental-methods/classical-laboratory/thermodynamics-experiments.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/classical-laboratory/electrical-calorimetry-cooling-correction.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
C, P, T_ON, K, T_ROOM = 881.8, 12.0, 600.0, 1 / 4000, 20.0
T_END = 1500.0


def temperature(t):
    """Exact solution of dT/dt = P/C - K (T - T_ROOM) with the heater on until T_ON."""
    if t <= T_ON:
        return T_ROOM + P / (C * K) * (1 - exp(-K * t))
    return T_ROOM + (temperature(T_ON) - T_ROOM) * exp(-K * (t - T_ON))


# panel (a): t in [0, 1500] s -> x in [60, 320]; T in [19, 29] C -> y in [250, 30]
def ax(t):
    return round(60 + t / T_END * 260)


def ay(T):
    return round(250 - (T - 19) / 10 * 220)


# panel (b): t in [600, 1500] s -> x in [420, 630]; ln(dT) in [1.7, 2.1] -> y in [250, 30]
def bx(t):
    return round(420 + (t - T_ON) / (T_END - T_ON) * 210)


def by(v):
    return round(250 - (v - 1.7) / 0.4 * 220)


def text(x, y, s, anchor="middle", size=12, color=INK, style=""):
    st = f' font-style="{style}"' if style else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{st}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Helvetica, Arial, sans-serif">']
# axes
for x0, x1 in ((60, 320), (420, 630)):
    out.append(f'<path d="M{x0} 30 V250 H{x1}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
# panel (a) ticks
for t in range(0, 1501, 300):
    out.append(f'<line x1="{ax(t)}" y1="250" x2="{ax(t)}" y2="255" stroke="{INK}"/>')
    out.append(text(ax(t), 268, t, size=11))
for T in range(20, 30, 2):
    out.append(f'<line x1="55" y1="{ay(T)}" x2="60" y2="{ay(T)}" stroke="{INK}"/>')
    out.append(text(51, ay(T) + 4, T, "end", 11))
out.append(text(190, 288, "time t (s)"))
out.append('<text x="22" y="140" font-size="12" text-anchor="middle" fill="#2b2724" transform="rotate(-90 22 140)">T (°C)</text>')
out.append(text(70, 22, "(a) heating and cooling", "start", 12))
# heater-off marker
out.append(f'<line x1="{ax(T_ON)}" y1="30" x2="{ax(T_ON)}" y2="250" stroke="{OCHRE}" stroke-dasharray="2 4"/>')
out.append(text(ax(T_ON) + 4, 244, "heater off", "start", 10, OCHRE))
# no-loss line
t_ideal = T_ROOM + P * T_ON / C
out.append(f'<line x1="{ax(0)}" y1="{ay(T_ROOM)}" x2="{ax(T_ON)}" y2="{ay(t_ideal)}" stroke="{BLUE}" '
           f'stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<rect x="{ax(T_ON) - 4}" y="{ay(t_ideal) - 4}" width="8" height="8" fill="{BLUE}"/>')
out.append(text(ax(T_ON) + 8, ay(t_ideal) - 4, f"no loss {t_ideal:.2f} °C", "start", 11, BLUE))
# simulated reading
pts = " ".join(f"{ax(t)},{ay(temperature(t))}" for t in range(0, 1501, 25))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2"/>')
t_meas = temperature(T_ON)
out.append(f'<circle cx="{ax(T_ON)}" cy="{ay(t_meas)}" r="4.5" fill="{RED}"/>')
out.append(text(ax(T_ON) + 8, ay(t_meas) + 30, f"read {t_meas:.2f} °C", "start", 11, RED))
# correction bracket
out.append(f'<line x1="{ax(T_ON) - 10}" y1="{ay(t_ideal)}" x2="{ax(T_ON) - 10}" y2="{ay(t_meas)}" '
           f'stroke="{INK}" stroke-width="1.2"/>')
out.append(text(ax(T_ON) - 14, (ay(t_ideal) + ay(t_meas)) // 2 + 4, f"{t_ideal - t_meas:.2f} K", "end", 11))
# panel (b)
for t in range(600, 1501, 300):
    out.append(f'<line x1="{bx(t)}" y1="250" x2="{bx(t)}" y2="255" stroke="{INK}"/>')
    out.append(text(bx(t), 268, t, size=11))
for i in range(5):
    v = 1.7 + 0.1 * i
    out.append(f'<line x1="415" y1="{by(v)}" x2="420" y2="{by(v)}" stroke="{INK}"/>')
    out.append(text(411, by(v) + 4, f"{v:.1f}", "end", 11))
out.append(text(525, 288, "time t (s)"))
out.append('<text x="380" y="140" font-size="12" text-anchor="middle" fill="#2b2724" transform="rotate(-90 380 140)">ln(ΔT/K)</text>')
out.append(text(430, 22, "(b) cooling: slope −k", "start", 12))
t0, t1 = T_ON, T_END
v0, v1 = log(temperature(t0) - T_ROOM), log(temperature(t1) - T_ROOM)
out.append(f'<line x1="{bx(t0)}" y1="{by(v0)}" x2="{bx(t1)}" y2="{by(v1)}" stroke="{GREEN}" '
           f'stroke-width="1.5" stroke-dasharray="2 3"/>')
for t in range(600, 1501, 100):
    v = log(temperature(t) - T_ROOM)
    x, y = bx(t), by(v)
    out.append(f'<polygon points="{x},{y - 6} {x - 5},{y + 4} {x + 5},{y + 4}" fill="{GREEN}"/>')
out.append(text(625, 70, f"k = 1/({1 / K:.0f} s)", "end", 11, GREEN))
out.append(text(625, 86, "ΔT = T − T_room", "end", 11))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
