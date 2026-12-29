"""Left: phosphorus P in a lake after external load is cut by 80% at t = 0, without and with release
from sediment. dP/dt = Lx/z + r S/z - (1/tau + s) P, dS/dt = s z P - (r + b) S.
Right: oxygen in the deep layer of a stratified lake, falling at (areal demand)/(thickness).
Used by: content/ecology/ecosystems-and-biosphere/eutrophication.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

Z, TAU, S_, P0 = 10, 4, 0.5, 120        # m, yr, 1/yr, ug/L (= mg/m3)
R, B = 0.08, 0.04                       # release and burial, 1/yr
D, O0 = 8, 11                           # thickness of deep layer (m), oxygen at onset (mg/L)


def simple(t):
    return P0 * (0.2 + 0.8 * exp(-(1 / TAU + S_) * t))


def with_release(tmax, n=70, sub=400):
    p, s = P0, S_ * Z * P0 / (R + B)
    load = 0.2 * (Z * P0 * (1 / TAU + S_) - R * s)
    out, h = [(0, p)], tmax / n / sub
    for i in range(1, n + 1):
        for _ in range(sub):
            dp = (load + R * s) / Z - (1 / TAU + S_) * p
            ds = S_ * Z * p - (R + B) * s
            p, s = p + h * dp, s + h * ds
        out.append((tmax * i / n, p))
    return out


if __name__ == "__main__":
    fig = Svg(660, 380, font=13)
    Y, H = 70, 240

    def axes(x0, w, xmax, xstep, ymax, ystep, title, ylabel, xlabel):
        fig.text(x0 + w / 2 - 5, 20, title, 14, weight="bold")
        fig.text(x0 - 35, 50, ylabel, anchor="start")
        fig.line(x0, Y, x0, Y + H)
        fig.line(x0, Y + H, x0 + w, Y + H)
        for t in range(0, xmax + 1, xstep):
            x = x0 + w * t / xmax
            fig.line(x, Y + H, x, Y + H + 5)
            fig.text(x, Y + H + 20, str(t))
        for v in range(0, ymax + 1, ystep):
            y = Y + H * (1 - v / ymax)
            fig.line(x0 - 5, y, x0, y)
            fig.text(x0 - 9, y + 5, str(v), anchor="end")
        fig.text(x0 + w / 2, Y + H + 45, xlabel)
        return lambda t, v: (x0 + w * t / xmax, Y + H * (1 - v / ymax))

    p = axes(50, 250, 40, 10, 120, 20, "Recovery after the load is cut", "phosphorus (µg/L)", "years after the cut")
    fig.path([p(40 * i / 90, simple(40 * i / 90)) for i in range(91)], BLUE, 2.5, "8 4")
    fig.path([p(*q) for q in with_release(40)], RED, 2.5)
    fig.text(*p(21, 72), "sediment releases P", color=RED)
    fig.text(*p(20, 10), "no release", color=BLUE)

    p = axes(385, 255, 150, 50, 12, 2, "Oxygen in the deep layer", "oxygen (mg/L)", "days after stratification")
    fig.line(*p(0, 2), *p(150, 2), width=1.2, dash="3 4")
    fig.text(*p(40, 2.25), "hypoxia below 2")
    fig.path([p(0, O0), p(150, O0 - 0.3 / D * 150)], BLUE, 2.5, "8 4")
    fig.path([p(0, O0), p(O0 * D / 0.9, 0), p(150, 0)], RED, 2.5)
    fig.text(*p(104, 8.3), "low demand", color=BLUE)
    fig.text(*p(30, 3.9), "high demand", color=RED)
    fig.save(__file__)
