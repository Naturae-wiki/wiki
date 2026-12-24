"""Left: conditional stability constants of edta complexes against pH, from the acid constants of the
ligand (hydroxide complexes neglected). Right: titration curves of calcium at three pH values.
Used by content/analytical-chemistry/quantitative-analysis/complexometric-titrations.md
"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

PK = [10.24, 6.16, 2.66, 2.0, 1.5, 0.0]
LOGK = {"Zn": 16.50, "Ca": 10.69, "Mg": 8.79}


def log_alpha(pH):
    term = total = 1
    for k in PK:
        term *= 10 ** (k - pH)
        total += term
    return -log10(total)


def pCa(v, pH, c=0.0100, v0=50.0):
    """50.0 mL of 0.0100 mol/L calcium, v mL of 0.0100 mol/L edta"""
    K, V = 10 ** (LOGK["Ca"] + log_alpha(pH)), v0 + v
    M, L = c * v0 / V, c * v / V
    b = K * (L - M) + 1                      # K x^2 + b x - M = 0, x = free calcium
    d = sqrt(b * b + 4 * K * M)
    return -log10(2 * M / (b + d) if b > 0 else (d - b) / (2 * K))


if __name__ == "__main__":
    fig = Svg(660, 340)
    X = lambda p: 60 + 25 * (p - 2)
    Y = lambda k: 275 - 13.5 * k
    fig.text(185, 24, "Conditional constants", 15, weight="bold")
    fig.line(60, Y(0), 320, Y(0))
    fig.line(60, Y(0), 60, 48)
    for k in (0, 4, 8, 12, 16):
        fig.line(55, Y(k), 60, Y(k))
        fig.text(51, Y(k) + 4.5, str(k), 13, anchor="end")
    for p in (2, 4, 6, 8, 10, 12):
        fig.line(X(p), Y(0), X(p), Y(0) + 5)
        fig.text(X(p), Y(0) + 21, str(p), 13)
    fig.text(185, 322, "pH", 13)
    fig.text(18, 165, "log K′", 14)
    fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 18 165)" ')
    fig.line(60, Y(8.3), 315, Y(8.3), INK, 1.2, "3 4")
    fig.text(66, Y(8.3) - 6, "needed", 13, INK, "start")
    for m, col, dash, hi in (("Zn", GREEN, "2 4", 8), ("Ca", BLUE, None, 12), ("Mg", RED, "8 4", 12)):
        pts = [(p, LOGK[m] + log_alpha(p)) for p in [2 + (hi - 2) * i / 60 for i in range(61)]]
        fig.path([(X(p), Y(k)) for p, k in pts if k >= 0], col, 2.4, dash)
    fig.text(X(7.2), Y(14.2), "Zn^{2+}", 14, GREEN, "end")
    fig.text(X(11), Y(11.5), "Ca^{2+}", 14, BLUE)
    fig.text(X(11), Y(6.6), "Mg^{2+}", 14, RED)

    X = lambda v: 400 + 2.7 * v
    Y = lambda p: 275 - 20 * p
    fig.text(520, 24, "Titration of Ca^{2+}", 15, weight="bold")
    fig.line(400, Y(0), 645, Y(0))
    fig.line(400, Y(0), 400, 48)
    for p in (0, 2, 4, 6, 8, 10):
        fig.line(395, Y(p), 400, Y(p))
        fig.text(391, Y(p) + 4.5, str(p), 13, anchor="end")
    for v in (0, 25, 50, 75):
        fig.line(X(v), Y(0), X(v), Y(0) + 5)
        fig.text(X(v), Y(0) + 21, str(v), 13)
    fig.text(520, 322, "volume of edta / mL", 13)
    fig.text(362, 165, "pCa", 14)
    fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 362 165)" ')
    vs = list(range(0, 48, 3)) + [48, 49, 49.5, 49.8, 49.9, 49.95, 50, 50.05, 50.1, 50.2, 50.5, 51, 52] + list(range(55, 91, 5))
    for pH, col, dash in ((10, BLUE, None), (8, OCHRE, "8 4"), (6, RED, "2 4")):
        fig.path([(X(v), Y(pCa(v, pH))) for v in vs], col, 2.4, dash)
        fig.text(X(72), Y(pCa(72, pH)) - 9, f"pH {pH}", 13, col)
    fig.save(__file__)
