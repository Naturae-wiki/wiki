"""A gene that activates itself, dx/dt = s + b x^2/(1 + x^2) - x with b = 2.5: production and loss (left),
and the response to a short and a long signal s = 0.3 (right), integrated with Runge-Kutta.
Used by content/developmental-biology/patterning-and-differentiation/cell-differentiation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

B, S = 2.5, 0.3
SHORT, LONG, END = 2.0, 4.0, 14.0


def rate(x, s):
    return s + B * x * x / (1 + x * x) - x


def run(pulse, dt=0.005):
    xs, x = [0.0], 0.0
    for i in range(round(END / dt)):
        s = S if i * dt < pulse - 1e-9 else 0.0
        k1 = rate(x, s)
        k2 = rate(x + dt * k1 / 2, s)
        k3 = rate(x + dt * k2 / 2, s)
        k4 = rate(x + dt * k3, s)
        x += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        xs.append(x)
    return xs


fig = Svg(660, 380, font=13)
# left panel: production and loss
X = lambda x: 55 + 98 * x
Y = lambda y: 310 - 98 * y
fig.text(175, 24, "Production and loss, no signal", size=14, weight="bold")
fig.arrow(55, 310, 312, 310)
fig.arrow(55, 310, 55, 45)
fig.path([(X(i / 32), Y(B * (i / 32) ** 2 / (1 + (i / 32) ** 2))) for i in range(81)], BLUE, 2.4)
fig.line(X(0), Y(0), X(2.5), Y(2.5), RED, 2, "6 4")
for v, full in ((0, 1), (0.5, 0), (2, 1)):
    fig.circle(X(v), Y(v), 5.5, fill=INK if full else "#ffffff", width=1.8)
for v, t in ((0, "0"), (0.5, "0.5"), (1, "1"), (2, "2")):
    fig.text(X(v), 330, t)
fig.text(180, 352, "protein concentration x")
fig.text(63, 52, "rate", anchor="start")
fig.text(X(1.5), Y(1.3), "loss", color=RED, anchor="start")
fig.text(X(1.08), Y(1.5), "production", color=BLUE, anchor="end")
fig.text(X(0.1), Y(0.85), "threshold", anchor="start")
fig.line(X(0.42), Y(0.8), X(0.48), Y(0.58), width=1)
fig.text(X(0.27), Y(0.06), "off", anchor="start")
fig.text(X(2.02), Y(1.76), "on", anchor="start")

# right panel: time courses
T = lambda t: 385 + 17.5 * t
Z = lambda x: 310 - 98 * x
fig.text(510, 24, "Short and long signal", size=14, weight="bold")
fig.arrow(385, 310, 645, 310)
fig.arrow(385, 310, 385, 45)
fig.line(385, Z(0.5), 635, Z(0.5), width=1, dash="3 4")
fig.text(632, Z(0.5) - 6, "threshold", anchor="end")
for pulse, col, dash in ((SHORT, OCHRE, "6 4"), (LONG, BLUE, None)):
    xs = run(pulse)
    print(pulse, "x at end of signal", round(xs[round(pulse / 0.005)], 3), "final", round(xs[-1], 3))
    fig.path([(T(i * 0.005), Z(xs[i])) for i in range(0, len(xs), 40)], col, 2.4, dash)
xs = run(END)
print("threshold crossed at", next(i for i, x in enumerate(xs) if x >= 0.5) * 0.005)
fig.text(T(5.2), Z(1.45), "long signal: stays on", color=BLUE, anchor="start", size=13)
fig.text(T(6.7), Z(0.26), "short signal: back to off", color=OCHRE, anchor="start")
fig.line(T(0), Z(2.3), T(SHORT), Z(2.3), OCHRE, 5)
fig.line(T(0), Z(2.42), T(LONG), Z(2.42), BLUE, 5)
fig.text(T(LONG) + 8, Z(2.32), "signal present", anchor="start")
for v in (0, 1, 2):
    fig.text(376, Z(v) + 4, str(v), anchor="end")
for v in (0, 2, 4, 8, 12):
    fig.text(T(v), 330, str(v))
fig.text(505, 352, "time (in protein lifetimes)")
fig.text(393, 60, "x", anchor="start")
fig.save(__file__)
