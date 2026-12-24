"""Hydrogen-air fuel cell with a proton-exchange membrane: scheme, and calculated voltage against current density.

Used by physical-chemistry/electrochemistry/fuel-cells. Model with assumed, typical parameters (80 °C):
V = E_cell - b log10((j + j_x)/j0) - r j + b_tr ln(1 - j/j_lim).
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE, GREEN

E, B, J0, JX, R, B_TR, J_LIM = 1.17, 0.070, 1e-6, 2e-3, 0.10, 0.030, 2.0


def losses(j):
    """activation, ohmic and transport losses in volts at j in A/cm^2"""
    return B * log10((j + JX) / J0), R * j, -B_TR * log(1 - j / J_LIM)


def voltage(j):
    return E - sum(losses(j))


if __name__ == "__main__":
    fig = Svg(660, 400)
    # scheme
    T, H = 130, 180
    for x, w, fill in ((30, 40, "#e9eef2"), (70, 42, "#8f959b"), (112, 46, "#f3e3c3"), (158, 42, "#8f959b"),
                       (200, 40, "#e9eef2")):
        fig.rect(x, T, w, H, fill, INK, 1.2)
    fig.path([(91, T), (91, 66), (110, 66)], INK, 2)
    fig.path([(160, 66), (179, 66), (179, T)], INK, 2)
    fig.rect(110, 48, 50, 36, "#ffffff", INK, 2, 4)
    fig.text(135, 71, "load", 14)
    fig.arrow(78, 118, 78, 78, RED, 2.2)
    fig.text(62, 104, "e^−", 14, RED)
    fig.arrow(192, 78, 192, 118, RED, 2.2)
    fig.text(211, 104, "e^−", 14, RED)
    fig.text(50, T - 26, "H_2", 14, anchor="end")
    fig.arrow(40, T - 18, 40, T + 24, BLUE, 2)
    fig.text(240, T - 26, "air", 14)
    fig.arrow(230, T - 18, 230, T + 24, BLUE, 2)
    for yy in (175, 225, 275):
        fig.arrow(116, yy, 154, yy, OCHRE, 2.2)
    fig.text(135, 206, "H^+", 14)
    fig.arrow(230, T + H - 30, 230, T + H + 22, BLUE, 2)
    fig.text(226, T + H + 38, "H_2O, N_2", 14)
    fig.text(135, 374, "membrane between two porous", 13)
    fig.text(135, 391, "electrodes with catalyst", 13)
    fig.text(91, T + H + 18, "anode", 13)
    fig.text(172, T + H + 18, "cathode", 13)
    # curve
    X0, X1, Y0, Y1 = 330, 640, 340, 40
    x = lambda j: X0 + j / 2 * (X1 - X0)
    y = lambda v: Y0 - v / 1.3 * (Y0 - Y1)
    fig.path([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1.5)
    for j in (0, 0.5, 1, 1.5, 2):
        fig.line(x(j), Y0, x(j), Y0 + 5)
        fig.text(x(j), Y0 + 20, f"{j:g}", 13)
    for v in (0, 0.4, 0.8, 1.2):
        fig.line(X0 - 5, y(v), X0, y(v))
        fig.text(X0 - 9, y(v) + 5, f"{v:g}", 13, anchor="end")
    fig.text((X0 + X1) / 2, Y0 + 42, "current density j, A/cm^2", 14)
    fig.text(X0 + 8, Y1 - 4, "cell voltage, V", 14, anchor="start")
    js = [2 * k / 400 for k in range(0, 10)] + [0.05 + 1.9 * k / 45 for k in range(46)] + [1.965, 1.98, 1.99, 1.995]
    tops = [[(x(j), y(E)) for j in js]]
    for n in (1, 2, 3):
        tops.append([(x(j), y(E - sum(losses(j)[:n]))) for j in js])
    for k, fill in enumerate(("#ecd9d3", "#f1e4c8", "#dbe4ea")):
        fig.path(tops[k] + tops[k + 1][::-1], "none", 0, None, fill, True)
    fig.line(X0, y(E), X1, y(E), INK, 1.6, "6 4")
    fig.path(tops[3], BLUE, 2.6)
    fig.text(X1, y(E) - 7, "equilibrium voltage, 1.17 V", 13, anchor="end")
    fig.text(x(1.0), y(0.95), "activation", 14, RED)
    fig.text(x(1.45), y(0.645) + 5, "ohmic", 13, OCHRE)
    fig.text(x(1.45), y(0.36), "transport", 13, BLUE)
    fig.arrow(x(1.7), y(0.4), x(1.86), y(0.53), BLUE, 1.2)
    fig.circle(x(1), y(voltage(1)), 4, INK, INK)
    fig.text(x(0.98), y(voltage(1)) + 22, f"{voltage(1):.2f} V", 13, anchor="end")
    fig.save(__file__)
