"""Left: dead organic carbon X on bare ground with constant input L, dX/dt = L - kX.
Right: nitrogen left in decaying litter for three initial C:N ratios. Decomposers with C:N = 10
keep a fraction e = 0.3 of the carbon they take up, so N/N0 = c [nb + (n0 - nb) c^(e/(1-e))]/n0
with c = exp(-0.7 t), and release starts when C:N falls to 10/0.3 = 33 (dots).
Used by: content/ecology/ecosystems-and-biosphere/decomposition-and-nutrient-cycling.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

L, E, NB, K = 400, 0.3, 1 / 10, 0.7


def stock(k, t):
    return L / k * (1 - exp(-k * t))


def nitrogen(ratio, t):
    c, n0 = exp(-K * t), 1 / ratio
    return c * (NB + (n0 - NB) * c ** (E / (1 - E))) / n0


def peak(ratio):
    """Time at which net release starts (C:N of the litter = 1/(E NB))."""
    c = ((1 - E) / (1 - 1 / (ratio * NB))) ** ((1 - E) / E)
    return -log(c) / K


if __name__ == "__main__":
    fig = Svg(660, 380, font=13)
    Y, H = 70, 240

    def axes(x0, w, xmax, xstep, ymax, ystep, title, ylabel, fmt):
        fig.text(x0 + w / 2 - 10, 20, title, 14, weight="bold")
        fig.text(x0 - 40, 50, ylabel, anchor="start")
        fig.line(x0, Y, x0, Y + H)
        fig.line(x0, Y + H, x0 + w, Y + H)
        for t in range(0, xmax + 1, xstep):
            x = x0 + w * t / xmax
            fig.line(x, Y + H, x, Y + H + 5)
            fig.text(x, Y + H + 20, str(t))
        for i in range(round(ymax / ystep) + 1):
            y = Y + H * (1 - i * ystep / ymax)
            fig.line(x0 - 5, y, x0, y)
            fig.text(x0 - 9, y + 5, fmt.format(i * ystep), anchor="end")
        fig.text(x0 + w / 2, Y + H + 45, "time (years)")
        return lambda t, v: (x0 + w * t / xmax, Y + H * (1 - v / ymax))

    p = axes(55, 200, 12, 3, 1600, 400, "Dead matter on the ground", "g C per m^2", "{:.0f}")
    for k, col, dash in ((0.25, BLUE, None), (1, OCHRE, "8 4"), (4, RED, "2 4")):
        fig.path([p(12 * i / 70, stock(k, 12 * i / 70)) for i in range(71)], col, 2.5, dash)
        x, y = p(12, stock(k, 12))
        fig.text(x + 6, y + 5, f"k = {k}", color=col, anchor="start")

    p = axes(390, 190, 4, 1, 2, 0.5, "Nitrogen left in the litter", "fraction of the initial amount", "{:.1f}")
    x1, y1 = p(0, 1)
    fig.line(x1, y1, p(4, 1)[0], y1, width=1, dash="3 4")
    for r, col, dash in ((100, BLUE, None), (50, OCHRE, "8 4"), (20, RED, "2 4")):
        fig.path([p(4 * i / 70, nitrogen(r, 4 * i / 70)) for i in range(71)], col, 2.5, dash)
        if r > 1 / (E * NB):
            fig.circle(*p(peak(r), nitrogen(r, peak(r))), 4.5, fill=INK)
        x, y = p(4, nitrogen(r, 4))
        fig.text(x + 6, y + 5, f"C:N {r}", color=col, anchor="start")
    fig.save(__file__)
