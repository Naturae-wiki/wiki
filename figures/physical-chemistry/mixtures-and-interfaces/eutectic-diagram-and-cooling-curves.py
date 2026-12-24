"""Left: calculated Bi-Cd diagram (ideal liquid, pure solids). Right: cooling curves on the same temperature axis,
from an enthalpy balance with constant rate of heat loss and the same heat capacity, 28 J/(mol K), for all phases.

Melting points and enthalpies of fusion from the mendeleev package: Bi 544.55 K, 11.0 kJ/mol; Cd 594.22 K, 6.11 kJ/mol.
Used by content/physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R, C = 8.314462618, 28.0
HB, TB, HC, TC = 11000, 544.55, 6110, 594.22
Y0, Y1 = 345, 50


def y(t):  # t in °C, 80 to 340
    return Y0 + (Y1 - Y0) * (t - 80) / 260


def tl(x):
    """Liquidus temperature / K at mole fraction x of Cd: the higher of the two curves."""
    a = 1 / (1 / TB - R / HB * log(1 - x)) if x < 1 else 0
    b = 1 / (1 / TC - R / HC * log(x)) if x > 0 else 0
    return max(a, b)


lo, hi = 0.3, 0.8
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if 1 / TB - R / HB * log(1 - m) < 1 / TC - R / HC * log(m) else (lo, m)
XE, TE = lo, tl(lo)
print("eutectic", XE, TE - 273.15)

fig = Svg(660, 402)


def px(x):
    return 48 + 290 * x


fig.rect(48, Y1, 290, Y0 - Y1, width=1.4)
for t in (100, 150, 200, 250, 300):
    fig.line(43, y(t), 48, y(t))
    fig.text(39, y(t) + 5, str(t), 13, anchor="end")
    fig.line(400, y(t), 405, y(t))
for x in (0, 0.2, 0.4, 0.6, 0.8, 1):
    fig.line(px(x), Y0, px(x), Y0 + 5)
    fig.text(px(x), Y0 + 20, f"{x:g}", 13)
fig.text(193, 387, "mole fraction of cadmium")
fig.text(193, 24, "Bismuth–cadmium (calculated), T / °C", weight="bold")
left = [i / 40 * XE for i in range(41)]
right = [XE + i / 40 * (1 - XE) for i in range(41)]
fig.path([(px(x), y(tl(x) - 273.15)) for x in left], BLUE, 2.4)
fig.path([(px(x), y(tl(x) - 273.15)) for x in right], BLUE, 2.4)
fig.line(px(0), y(TE - 273.15), px(1), y(TE - 273.15), RED, 2.2, "8 4")
fig.circle(px(XE), y(TE - 273.15), 5, fill=INK)
fig.text(px(XE), y(TE - 273.15) + 20, "E", 14, weight="bold")
fig.line(px(0.2), y(318), px(0.2), y(88), INK, 1.3, "3 4")
fig.text(px(0.2), y(324), "a", 14, weight="bold")
fig.text(px(0.55), y(270), "liquid", 14, BLUE, weight="bold")
fig.text(px(0.022), y(152), "Bi(s) + liquid", 13, anchor="start", box=True)
fig.text(px(0.975), y(152), "liquid + Cd(s)", 13, anchor="end")
fig.text(px(0.55), y(96), "Bi(s) + Cd(s)", 13)

# cooling curves: enthalpy removed since the start, in kJ/mol, from 330 °C
fig.line(405, Y1, 405, Y0)
fig.line(405, Y0, 648, Y0)
fig.text(526, 387, "time")
fig.text(526, 24, "Cooling curves", weight="bold")
S = 243 / 47


def curve(x, x0, color, label):
    pts, t0 = [], 325 + 273.15
    top, end = (TB if x == 0 else tl(x)), 95 + 273.15

    def lost(t):
        if t >= top:
            s = 0
        elif x == 0:
            s = 1
        else:
            xl = 1 - exp(-HB / R * (1 / t - 1 / TB)) if t > TE else XE
            s = 1 - x / xl
        return (C * (t0 - t) + s * HB) / 1000
    for k in range(0, 41):
        t = top + (TE - top) * k / 40
        if k == 0:
            pts += [(0, t0), (lost(t), t)]
        elif 0 < x < XE - 1e-6:
            pts.append((lost(t), t))
    if x == 0:
        pts.append((lost(top - 1e-9), top))
        after = lambda t: lost(t)
    else:
        whole = (1 - x) * HB + x * HC
        after = lambda t: (C * (t0 - t) + whole) / 1000
        pts.append((after(TE), TE))
    pts.append((after(end), end))
    fig.path([(x0 + S * h, y(t - 273.15)) for h, t in pts], color, 2.4)
    fig.text(x0 - 6, y(329), label, 14, color, "start", "bold")


curve(0, 418, INK, "pure Bi")
curve(0.2, 490, RED, "a")
curve(XE, 552, BLUE, "E")
fig.save(__file__)
