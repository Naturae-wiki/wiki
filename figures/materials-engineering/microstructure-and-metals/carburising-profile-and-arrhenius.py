import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

from math import erf

R = 8.314
D = lambda D0, Q, T: D0 * np.exp(-Q / (R * T))

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4))

# Left: carbon profiles at 950 C, core 0.20 %, surface 1.0 %
Dc = D(2.3e-5, 148e3, 1223)
x = np.linspace(0, 3, 50)
for h, ls, col, xt in [(2, ":", GREEN, 0.38), (9.56, "-", RED, 0.95), (38.3, "--", BLUE, 1.75)]:
    f = lambda s: 1.0 - 0.8 * erf(s * 1e-3 / (2 * np.sqrt(Dc * h * 3600)))
    a.plot(x, [f(s) for s in x], ls, color=col, lw=2)
    a.text(xt + 0.06, f(xt) + 0.02, f"{h:.2g} h", color=col)
a.axhline(0.4, color=INK, lw=0.8)
a.text(2.98, 0.415, "0.40 %", ha="right", color=INK)
for s in (1, 2):
    a.plot([s], [0.4], "o", color=INK, ms=5)
a.set(xlim=(0, 3), ylim=(0, 1.05), xlabel="depth (mm)", ylabel="carbon (wt %)", title="Carburising at 950 °C")

# Right: Arrhenius plot
for D0, Q, t1, t2, ls, col, lab, pos in [
    (6.2e-7, 80e3, 500, 912, "-", BLUE, "C in ferrite", (0.97, 2.5e-10)),
    (2.3e-5, 148e3, 727, 1147, "--", RED, "C in austenite", (0.88, 1.2e-13)),
    (5.0e-5, 284e3, 912, 1394, ":", INK, "Fe in austenite", (0.86, 2e-17)),
]:
    T = np.array([t1, t2]) + 273
    b.semilogy(1000 / T, D(D0, Q, T), ls, color=col, lw=2)
    b.text(*pos, lab, color=col)
b.set(xlim=(0.55, 1.35), ylim=(1e-18, 1e-8), xlabel="1000/T  (1/K)", ylabel="D (m²/s)", title="Diffusion in iron")
a.set_xticks([0, 1, 2, 3])
a.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1])
b.set_xticks([0.6, 0.8, 1, 1.2])
fig.tight_layout()
save(fig)
