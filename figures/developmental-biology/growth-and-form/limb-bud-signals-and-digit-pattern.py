"""Signalling centres of a limb bud, and an exponential Shh profile read by three thresholds in a normal
wing bud and in a widened bud with a second polarising region. Decay length from a 5.5-fold fall between
the middles of neighbouring thirds of the bud. Used by developmental-biology/growth-and-form/limb-development.
"""
import sys
from math import cos, exp, log, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

LAM = (1 / 3) / log(5.5)
TH = (1 / 3, 1 / 9, 1 / 27)


def conc(x, w, graft):
    return exp(-x / LAM) + (exp(-(w - x) / LAM) if graft else 0)


def zones(w, graft, n=20000):
    out, last = [], None
    for i in range(n + 1):
        c = conc(w * i / n, w, graft)
        z = 3 - sum(c < t for t in TH)
        if z != last:
            out.append([z, w * i / n, None])
            last = z
        out[-1][2] = w * i / n
    return out


if __name__ == "__main__":
    fig = Svg(660, 400, font=13)
    fig.text(140, 22, "Signalling centres", size=14, weight="bold")
    CX, CY, A, B = 80, 205, 145, 95

    def rim(t, k=1.0):
        return CX + k * A * cos(t), CY - k * B * sin(t)
    fig.path([(CX, CY - B - 25)] + [rim(pi / 2 - pi * i / 40) for i in range(41)] + [(CX, CY + B + 25)], INK, 1.8)
    # polarising region: a patch on the posterior margin
    patch = [rim(-pi * (0.16 + 0.24 * i / 14)) for i in range(15)]
    fig.path(patch + [rim(-pi * (0.4 - 0.24 * i / 14), 0.68) for i in range(15)], RED, 1.5, fill="#e3b9ae", close=True)
    fig.path([rim(pi * (0.33 - 0.5 * i / 30), 1.03) for i in range(31)], BLUE, 7)
    fig.text(178, 92, "apical ridge: FGFs", color=BLUE, anchor="start")
    fig.text(170, 312, "polarising region:", color=RED, anchor="start")
    fig.text(170, 329, "Sonic hedgehog", color=RED, anchor="start")
    fig.arrow(136, 238, 136, 172, RED, 1.8)
    fig.text(127, 208, "Shh", color=RED, anchor="end")
    fig.arrow(216, 200, 164, 200, BLUE, 1.8)
    fig.text(190, 191, "FGF", color=BLUE)
    fig.text(CX - 8, 80, "anterior", anchor="end")
    fig.text(CX - 8, 340, "posterior", anchor="end")
    fig.arrow(40, 325, 40, 90, INK, 1.2, both=True)
    fig.arrow(88, 365, 232, 365, INK, 1.2)
    fig.text(82, 369, "proximal", anchor="end")
    fig.text(238, 369, "distal", anchor="start")

    X0, W, TOP, BASE = 355, 285, 60, 330
    SX, SY = W / 1.3, (BASE - TOP) / log(1.2 / 0.0045)
    X = lambda x: X0 + x * SX
    Y = lambda c: BASE - log(c / 0.0045) * SY
    fig.text(X0 + W / 2, 22, "Reading the Shh signal", size=14, weight="bold")
    fig.line(X0, BASE, X0 + W, BASE)
    fig.line(X0, BASE, X0, TOP - 8)
    for v in (1, 0.1, 0.01):
        fig.line(X0 - 5, Y(v), X0, Y(v))
        fig.text(X0 - 9, Y(v) + 4, f"{v:g}", anchor="end")
    fig.text(X0 + 4, 46, "C / C_0 (logarithmic)", anchor="start")
    for v in (0, 0.5, 1):
        fig.line(X(v), BASE, X(v), BASE + 5)
        fig.text(X(v), BASE + 20, f"{v:g}")
    fig.text(X0 + W / 2, BASE + 40, "distance from posterior margin / normal width")
    for t in TH:
        fig.line(X0, Y(t), X0 + W, Y(t), OCHRE, 1.2, "2 4")
    for d, y in ((3, (Y(1) + Y(TH[0])) / 2), (2, (Y(TH[0]) + Y(TH[1])) / 2), (1, (Y(TH[1]) + Y(TH[2])) / 2)):
        fig.text(X(0.5) if d == 3 else X(1.27), y + 5, f"digit {d}", color=OCHRE, anchor="middle" if d == 3 else "end")
    fig.path([(X(i / 60), Y(conc(i / 60, 1, False))) for i in range(61)], BLUE, 2.4)
    fig.path([(X(1.3 * i / 90), Y(conc(1.3 * i / 90, 1.3, True))) for i in range(91)], RED, 2.2, "7 4")
    fig.text(X(0.72), Y(0.0135), "normal", color=BLUE, anchor="end")
    fig.text(X(1.08), Y(0.5), "with graft", color=RED, anchor="end")
    fig.save(__file__)
    print("lambda", LAM, "zone width", LAM * log(3), "mid equal width", 2 * exp(-0.5 / LAM), "mid 1.3", 2 * exp(-0.65 / LAM))
    for w, g in ((1, False), (1, True), (1.3, True)):
        print(w, g, [(z, round(a, 3), round(b, 3), round(b - a, 3)) for z, a, b in zones(w, g)])
