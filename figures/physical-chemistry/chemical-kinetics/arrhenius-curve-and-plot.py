"""Left: k(T)/k(298 K) for three activation energies. Right: Arrhenius plots of two measured reactions.

Rate constants from Chemistry 2e (CC BY 4.0), modules m68791 and m68793: cyclobutane -> 2 ethene at
325 and 500 °C (1/s), and 2 HI -> H2 + I2 at five temperatures (L/mol/s), with fitted lines.
Used by content/physical-chemistry/chemical-kinetics/arrhenius-equation.md
"""
import sys
from math import exp, log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R = 8.314462618
CYC = [(598.15, 6.1e-8), (773.15, 9.2e-3)]
HI = [(555, 3.52e-7), (575, 1.22e-6), (645, 8.59e-5), (700, 1.16e-3), (781, 3.95e-2)]
Y0, Y1 = 330, 50


def axes(fig, x0, x1, xr, yr, xt, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * (x - xr[0]) / (xr[1] - xr[0]), Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for x in xt:
        a, _ = px(x, yr[0])
        fig.line(a, Y0, a, Y0 + 5)
        fig.text(a, Y0 + 20, f"{x:g}", 13)
    for y in yt:
        _, b = px(xr[0], y)
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 9, b + 5, str(y).replace("-", "−"), 13, anchor="end")
    fig.text((x0 + x1) / 2, 372, xlab)
    fig.text((x0 + x1) / 2, 24, title)
    return px


fig = Svg(660, 390)
L = axes(fig, 45, 300, (280, 330), (0, 10), range(280, 331, 10), range(0, 11, 2), "temperature / K",
         "k(T) / k(298 K)")
for Ea, color, dash, tmax in ((25, GREEN, "2 5", 330), (50, BLUE, "9 5", 330), (100, RED, None, 330)):
    pts = []
    for i in range(101):
        T = 280 + (tmax - 280) * i / 100
        r = exp(-Ea * 1000 / R * (1 / T - 1 / 298.15))
        if r <= 10:
            pts.append(L(T, r))
    fig.path(pts, color, 2.3, dash)
fig.text(*L(313.5, 9.1), "100 kJ/mol", 13, RED, "end", "bold")
fig.text(*L(330, 7.4), "50 kJ/mol", 13, BLUE, "end", "bold")
fig.text(*L(329, 1.15), "25 kJ/mol", 13, GREEN, "end", "bold")

P = axes(fig, 385, 640, (1.2, 1.9), (-8, 0), (1.2, 1.4, 1.6, 1.8), range(-8, 1, 2), "1000 K / T",
         "log_{10} of k (in its unit)")
for data, color, dash, square in ((HI, BLUE, "9 5", True), (CYC, RED, None, False)):
    xs, ys = [1 / T for T, _ in data], [log(k) for _, k in data]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    lnA = my - s * mx
    print(f"Ea = {-s * R / 1000:.1f} kJ/mol, A = {exp(lnA):.2e}")
    a, z = min(xs) - 2e-5, max(xs) + 2e-5
    fig.line(*P(1000 * a, (lnA + s * a) / log(10)), *P(1000 * z, (lnA + s * z) / log(10)), color, 2.2, dash)
    for T, k in data:
        x, y = P(1000 / T, log10(k))
        if square:
            fig.rect(x - 4, y - 4, 8, 8, fill=color, stroke=color)
        else:
            fig.circle(x, y, 4.5, fill=color, stroke=color)
fig.text(*P(1.58, -3.1), "HI", 13, BLUE, "start", "bold")
fig.text(*P(1.58, -3.6), "185 kJ/mol", 13, BLUE, "start")
fig.text(*P(1.43, -5.6), "cyclobutane", 13, RED, "end", "bold")
fig.text(*P(1.43, -6.1), "262 kJ/mol", 13, RED, "end")
fig.save(__file__)
