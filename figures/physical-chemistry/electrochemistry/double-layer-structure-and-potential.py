"""Left: schematic Stern double layer at a positively charged electrode. Right: potential against distance at 100 mV,
0.01 mol/L 1:1 electrolyte, water at 25 °C, in the Helmholtz, Gouy-Chapman and Stern models (compact layer 0.35 nm
thick with capacitance 0.20 F/m2).

Used by content/physical-chemistry/electrochemistry/electrical-double-layer.md
"""
import sys
from math import asinh, atanh, exp, sinh, sqrt, tanh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

VT, EPS, KAP = 0.0256926, 78.4 * 8.8541878e-12, 3.2893e9 * sqrt(0.01)
PRE, CH, D, P0 = 0.117331 * sqrt(0.01), 0.20, 0.35, 0.100     # Grahame prefactor C/m2; F/m2; nm; V
lo, hi = 0.0, P0                                               # solve psi_d + sigma/CH = P0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid + PRE * sinh(mid / (2 * VT)) / CH < P0 else (lo, mid)
PD = lo


def gc(p0, x):                                                 # x in nm from the start of the diffuse layer
    return 4 * VT * atanh(tanh(p0 / (4 * VT)) * exp(-KAP * x * 1e-9))


if __name__ == "__main__":
    fig = Svg(660, 350)
    fig.text(150, 22, "Layers (schematic)", 15, weight="bold")
    fig.rect(24, 44, 34, 236, fill="#ddd6c8", stroke=INK)
    for n in range(7):
        fig.text(41, 70 + 33 * n, "+", 17, RED, weight="bold")

    def ion(x, y, s, shell=True):
        col = BLUE if s == "−" else RED
        if shell:
            fig.raw(f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="#9b9488" stroke-dasharray="2 3"/>')
        fig.circle(x, y, 9, fill="#fbf8f2", stroke=col, width=1.6)
        fig.text(x, y + 5, s, 14, col, weight="bold")

    fig.line(68, 48, 68, 292, INK, 1.1, "3 3")
    fig.line(76, 48, 76, 306, INK, 1.1, "7 3")
    for y in (64, 104, 180, 218, 258):
        ion(76, y, "−")
    ion(68, 142, "−", False)
    for x, y, s in ((118, 82, "−"), (128, 160, "−"), (120, 236, "−"), (166, 118, "−"), (160, 200, "+"), (176, 262, "−"),
                    (178, 66, "+"), (224, 92, "−"), (214, 166, "+"), (226, 226, "−"), (262, 134, "+"), (268, 262, "+"), (262, 190, "−"), (272, 66, "+")):
        ion(x, y, s)
    fig.text(65, 303, "IHP", 13, anchor="end")
    fig.text(80, 319, "OHP", 13, anchor="start")
    fig.arrow(120, 294, 286, 294, both=True)
    fig.text(202, 312, "diffuse layer", 13)

    X, Y, W, H = 382, 285, 260, 230

    def p(x, v):
        return X + W * x / 10, Y - H * v / 0.1

    fig.text(X + W / 2, 22, "Potential at 0.01 mol/L", 15, weight="bold")
    fig.line(X, Y, X + W + 6, Y)
    fig.line(X, Y, X, Y - H - 8)
    for v in range(0, 101, 20):
        fig.line(X - 5, p(0, v / 1e3)[1], X, p(0, v / 1e3)[1])
        fig.text(X - 8, p(0, v / 1e3)[1] + 5, str(v), 13, anchor="end")
    for x in range(0, 11, 2):
        fig.line(p(x, 0)[0], Y, p(x, 0)[0], Y + 5)
        fig.text(p(x, 0)[0], Y + 20, str(x), 13)
    fig.text(X + W / 2, Y + 43, "distance from the surface / nm", 13)
    fig.raw(f'<text transform="translate(340 168) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
            'potential / mV</text>')
    xs = [10 * (n / 60) ** 1.6 for n in range(61)]
    fig.path([p(0, P0), p(D, 0)], OCHRE, 2.4, "2 4")
    fig.path([p(x, gc(P0, x)) for x in xs], RED, 2.4, "9 4")
    fig.path([p(0, P0)] + [p(D + x, gc(PD, x)) for x in xs if x + D <= 10], BLUE, 2.8)
    fig.line(*p(1.75, .084), *p(0.12, .084), OCHRE, 1)
    fig.text(*p(1.85, .082), "Helmholtz", 14, OCHRE, "start")
    fig.text(*p(3.0, .035), "Gouy-Chapman", 14, RED, "start")
    fig.line(*p(3.6, .058), *p(D, PD), BLUE, 1)
    fig.text(*p(3.7, .056), f"Stern, {PD * 1e3:.0f} mV at the OHP", 13, BLUE, "start")
    fig.save(__file__)
