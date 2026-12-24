"""Left: model Tafel lines for the evolution of chlorine and of oxygen on an oxide-coated anode in acidic brine.
Right: voltage of a membrane cell split into its parts, with an ordinary and with an oxygen-consuming cathode.

Equilibrium potentials at 25 °C from Chemistry 2e m68870 and the Nernst equation: chloride 5 mol/L, pH 3, NaOH
10.8 mol/L, gases at 1 bar, ideal solutions. Exchange current densities (10 and 6e-5 A/m2), Tafel slopes (40 and
60 mV per decade) and the losses in the right panel are assumed, realistic values, not measurements.
Used by inorganic-chemistry/industrial-inorganic-chemistry/chlor-alkali-process.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

D = 0.05916
E_CL, E_O2 = 1.358 - D * log10(5), 1.229 - 3 * D
E_H2, E_ODC = -0.828 - D * log10(10.8), 0.401 - D * log10(10.8)
J_CL = lambda e: 10 * 10 ** ((e - E_CL) / 0.040)
J_O2 = lambda e: 6e-5 * 10 ** ((e - E_O2) / 0.060)

if __name__ == "__main__":
    fig = Svg(660, 390)
    X, Y = lambda e: 58 + 560 * (e - 1.0), lambda lj: 260 - 38 * lj
    fig.text(14, 20, "log_{10} of current density / (A/m^2)", 14, weight="bold", anchor="start")
    fig.path([(58, Y(5.6)), (58, Y(-2)), (330, Y(-2))], INK, 1.6)
    for v in range(-2, 6, 1):
        fig.line(53, Y(v), 58, Y(v))
        fig.text(49, Y(v) + 5, str(v).replace("-", "−"), 13, anchor="end")
    for e in (1.0, 1.1, 1.2, 1.3, 1.4):
        fig.line(X(e), Y(-2), X(e), Y(-2) + 5)
        fig.text(X(e), Y(-2) + 20, f"{e:.1f}", 13)
    fig.text(190, 378, "potential of the anode / V", 14)
    e5 = E_CL + 0.040 * log10(500)
    fig.line(X(E_CL + 0.012), Y(log10(J_CL(E_CL + 0.012))), X(1.445), Y(log10(J_CL(1.445))), RED, 2.6)
    e0 = E_O2 + 0.060 * log10(1e-2 / 6e-5)
    fig.line(X(e0), Y(-2), X(1.47), Y(log10(J_O2(1.47))), BLUE, 2.4, "7 4")
    fig.line(X(e5), Y(log10(5000)), X(e5), Y(-2), "#8d857a", 1.2, "2 4")
    for j, c in ((J_CL(e5), RED), (J_O2(e5), BLUE)):
        fig.circle(X(e5), Y(log10(j)), 4.5, c, c)
    fig.text(X(e5) - 12, Y(log10(5000)) + 5, "chlorine 5000", 13, RED, "end")
    fig.text(X(e5) + 7, Y(1.35), "oxygen", 13, BLUE, "start")
    fig.text(X(e5) + 7, Y(0.92), "100", 13, BLUE, "start")
    for e, name, c in ((E_O2, "O_2/H_2O", BLUE), (E_CL, "Cl_2/Cl^−", RED)):
        fig.arrow(X(e), Y(-0.7), X(e), Y(-1.95), c, 1.8)
        fig.text(X(e) + 7, Y(-1.35), name, 13, c, "start")
    fig.line(362, 15, 362, 375, "#c9c0b3", 1)

    fig.text(376, 20, "Cell voltage / V", 14, weight="bold", anchor="start")
    V = lambda v: 336 - 90 * v
    fig.path([(405, V(3.3)), (405, V(0)), (650, V(0))], INK, 1.6)
    for v in range(4):
        fig.line(400, V(v), 405, V(v))
        fig.text(396, V(v) + 5, str(v), 13, anchor="end")
    for x, ec, parts, name in ((420, E_H2, (0.11, 0.09, 0.60), "H_2 cathode"), (540, E_ODC, (0.11, 0.35, 0.60), "O_2 cathode")):
        base = 0
        for h, c, fill, lab in ((E_CL - ec, INK, "#ece4d6", "equilibrium"), (parts[0], RED, "#ead2cb", ""),
                                (parts[1], BLUE, "#d3dfe7", ""), (parts[2], OCHRE, "#f1e3c8", "resistance")):
            fig.rect(x, V(base + h), 95, 90 * h, fill, c, 1.4)
            if lab:
                fig.text(x + 47, V(base + h / 2) + (-3 if h > 0.8 else 5), lab, 13, c)
            if h > 0.8:
                fig.text(x + 47, V(base + h / 2) + 14, f"{h:.2f}", 13, c)
            base += h
        fig.text(x + 47, V(base) - 7, f"{base:.1f} V", 14, weight="bold")
        fig.text(x + 47, V(0) + 20, name, 13)
        print(name, E_CL - ec, base)
    fig.text(527, V(0) + 40, "thin bands: overpotentials (anode, cathode)", 13)
    fig.save(__file__)
    print(E_CL, E_O2, E_H2, E_ODC, e5, J_O2(e5), J_CL(e5) / (J_CL(e5) + J_O2(e5)))
