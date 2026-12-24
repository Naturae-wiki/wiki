"""Left: schematic cross-section of a bomb calorimeter. Right: temperature record computed from
dT/dt = DT_AD r(t) - K (T - T_ENV) + S (first-order heat release r, leak K, stirring S), with
straight lines fitted before ignition and after the reaction and extrapolated to the time that
makes the two shaded areas equal. The model rise is DT_AD = 2.374 K.
Used in general-chemistry/thermochemistry/reaction-calorimetry.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

DT_AD, K, S, T_ENV, T0 = 2.374, 0.014, 0.004, 25.0, 24.6     # K, 1/min, K/min, C, C
T_IGN, TAU, T_END, DT = 5.0, 0.6, 20.0, 0.001                # min
N = round(T_END / DT)
ts = [i * DT for i in range(N + 1)]
Ts = [T0]
for t in ts[:-1]:
    r = exp(-(t + DT / 2 - T_IGN) / TAU) / TAU if t + DT / 2 > T_IGN else 0
    Ts.append(Ts[-1] + DT * (DT_AD * r - K * (Ts[-1] - T_ENV) + S))


def fit(a, b):
    p = [(t, T) for t, T in zip(ts, Ts) if a <= t <= b]
    mt, mT = sum(t for t, _ in p) / len(p), sum(T for _, T in p) / len(p)
    m = sum((t - mt) * (T - mT) for t, T in p) / sum((t - mt) ** 2 for t, _ in p)
    return lambda t: mT + m * (t - mt)


before, after = fit(0, T_IGN), fit(10, 16)


def areas(tx):
    """Areas between record and lines, left and right of tx."""
    left = sum(T - before(t) for t, T in zip(ts, Ts) if T_IGN <= t <= tx) * DT
    right = sum(after(t) - T for t, T in zip(ts, Ts) if tx < t <= 10) * DT
    return left, right


lo, hi = T_IGN, 10.0
for _ in range(25):
    mid = (lo + hi) / 2
    a, b = areas(mid)
    lo, hi = (mid, hi) if a < b else (lo, mid)
TX = (lo + hi) / 2
RISE = after(TX) - before(TX)

fig = Svg(660, 370, 14)
# calorimeter
fig.rect(20, 70, 210, 260, "#e6ddca", INK, 1.5, 6)
fig.rect(38, 88, 174, 224, "#dbe7ee", INK, 1.5)
fig.rect(80, 150, 90, 125, "#8f8a83", INK, 1.5, 8)
fig.rect(91, 161, 68, 103, "#fbf8f2", INK, 1.2, 4)
fig.line(110, 45, 110, 222, BLUE)
fig.line(140, 45, 140, 222, BLUE)
fig.path([(110, 222), (118, 233), (125, 226), (132, 233), (140, 222)], BLUE, 1.4)
fig.path([(108, 232), (112, 246), (138, 246), (142, 232)], INK, 2)
fig.path([(113, 240), (137, 240), (136, 245), (114, 245)], RED, 1, fill=RED, close=True)
fig.text(125, 36, "ignition wires", 13, BLUE)
fig.text(125, 190, "O_2", 14, box=True)
fig.line(58, 63, 58, 285, RED, 3)
fig.text(12, 57, "thermometer", 13, RED, "start")
fig.line(192, 50, 192, 290)
fig.line(180, 290, 204, 290, width=3)
fig.text(202, 60, "stirrer", 13, anchor="start")
fig.text(125, 299, "water", 14, BLUE)
fig.line(159, 270, 244, 300, width=1)
fig.text(247, 305, "steel", 13, anchor="start")
fig.line(142, 242, 244, 235, width=1)
fig.text(247, 240, "sample", 13, anchor="start")
fig.text(125, 350, "insulating jacket", 13)

# record
X = lambda t: 360 + 14 * t
Y = lambda T: 305 - 85 * (T - 24.4)
step = [i for i in range(0, N + 1) if i % 250 == 0]
for a, b, line in ((T_IGN, TX, before), (TX, 10, after)):
    seg = [i for i in range(0, N + 1, 100) if a <= ts[i] <= b]
    fig.path([(X(ts[i]), Y(Ts[i])) for i in seg] + [(X(ts[i]), Y(line(ts[i]))) for i in (seg[-1], seg[0])],
             "none", 0, fill="#d9c08f", close=True)
fig.line(360, 305, 648, 305)
fig.line(360, 305, 360, 70)
for t in (0, 5, 10, 15, 20):
    fig.line(X(t), 305, X(t), 310)
    fig.text(X(t), 325, str(t), 13)
for T in (24.5, 25.0, 25.5, 26.0, 26.5, 27.0):
    fig.line(355, Y(T), 360, Y(T))
    fig.text(351, Y(T) + 5, f"{T:.1f}", 13, anchor="end")
fig.text(504, 346, "time (min)", 13)
fig.text(322, 56, "temperature (°C)", 13, anchor="start")
fig.path([(X(t), Y(before(t))) for t in (0, 8.5)], BLUE, 1.5, "6 4")
fig.path([(X(t), Y(after(t))) for t in (4, 20)], BLUE, 1.5, "6 4")
fig.path([(X(ts[i]), Y(Ts[i])) for i in step], INK, 2.2)
fig.arrow(X(TX), Y(before(TX)), X(TX), Y(after(TX)), RED, 2, both=True)
fig.text(X(8.2), Y(25.5), f"ΔT = {RISE:.2f} K", 14, RED, "start")
fig.text(X(T_IGN) - 6, Y(24.95), "ignition", 13, anchor="end")
fig.line(X(T_IGN) - 4, Y(24.93), X(T_IGN), Y(Ts[round(T_IGN / DT)]) - 3, width=1)
fig.save(__file__)
print(f"extrapolated rise {RISE:.4f} K at {TX:.2f} min; highest minus first {max(Ts) - T0:.3f} K; "
      f"highest minus ignition {max(Ts) - Ts[round(T_IGN / DT)]:.3f} K; areas {areas(TX)}")
