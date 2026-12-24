"""Standard reaction Gibbs energy against temperature for the four sign combinations of
enthalpy and entropy, with 298 K data (Chemistry 2e, Appendix G) held constant.
Used by content/general-chemistry/thermochemistry/gibbs-energy-of-reaction.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

# label, enthalpy kJ/mol, entropy J/(mol K), colour, dash, label offset from the right end
R = [("3/2 O_2 → O_3", 142.70, -68.90, RED, "2 4"),
     ("N_2 + 3 H_2 → 2 NH_3", -91.80, -198.10, BLUE, None),
     ("C + H_2O → CO + H_2", 131.30, 133.86, OCHRE, "9 5"),
     ("C + 1/2 O_2 → CO", -110.52, 89.36, GREEN, "10 4 2 4")]
SIGNS = ["ΔH > 0, ΔS < 0", "ΔH < 0, ΔS < 0", "ΔH > 0, ΔS > 0", "ΔH < 0, ΔS > 0"]

fig = Svg(660, 420)
X = lambda t: 70 + (t - 300) * 390 / 900
Y = lambda g: 200 - g * 0.6
fig.line(70, 40, 70, 365)
for g in (-200, -100, 0, 100, 200):
    fig.line(65, Y(g), 70, Y(g))
    fig.text(61, Y(g) + 5, str(g).replace("-", "−"), 13, anchor="end")
fig.line(70, 365, 460, 365)
for t in range(300, 1201, 100):
    fig.line(X(t), 365, X(t), 370)
    if t % 300 == 0:
        fig.text(X(t), 385, str(t), 13)
fig.line(70, Y(0), 460, Y(0), width=1)
fig.text(265, 408, "Temperature T / K", 14)
fig.text(70, 24, "Δ_rG° / (kJ/mol)", 14, anchor="start")
fig.text(78, Y(0) - 7, "Δ_rG° > 0", 13, anchor="start")
fig.text(258, Y(0) + 18, "Δ_rG° < 0", 13)
for (name, h, s, c, dash), sign in zip(R, SIGNS):
    g = lambda t: h - t * s / 1000
    fig.path([(X(300), Y(g(300))), (X(1200), Y(g(1200)))], c, 2.2, dash)
    y = Y(g(1200))
    fig.text(468, y + 1, name, 14, c, "start")
    fig.text(468, y + 18, sign, 13, c, "start")
    t0 = 1000 * h / s
    if 300 < t0 < 1200:
        fig.circle(X(t0), Y(0), 4.5, fill=c, stroke=c)
        fig.text(X(t0) + (10 if s < 0 else -2), Y(0) + (20 if s < 0 else 24), f"{t0:.0f} K", 13, c, "start" if s < 0 else "end")
fig.save(__file__)
