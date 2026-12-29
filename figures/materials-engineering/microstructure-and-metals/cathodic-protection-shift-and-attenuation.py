import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.ticker import NullLocator

# mixed-potential diagram: Tafel iron (60 mV/decade), oxygen at its diffusion limit, potentials vs Cu/CuSO4
E0, jl, ba = -0.55, 0.10, 0.060
fig, (a, c) = plt.subplots(1, 2, figsize=(9.2, 4), layout="constrained")
E = np.linspace(-0.70, -0.49, 20)
a.semilogx(jl * 10 ** ((E - E0) / ba), E, color=RED)
a.plot([jl, jl], [-0.75, -0.45], "--", color=BLUE)
a.plot(jl, E0, "o", color=INK)
a.annotate("free corrosion", (jl, E0), (0.13, -0.575), color=INK)
ep = E0 - 0.10; jp = jl * 10 ** (-0.10 / ba)
a.plot([jp, jl], [ep, ep], color=INK, lw=1); a.plot(jp, ep, "s", color=INK)
a.text(0.016, ep + 0.007, "applied current", ha="center")
a.text(6.5e-4, -0.62, "iron\ndissolves", color=RED); a.text(0.115, -0.72, "oxygen\nreduction", color=BLUE)
a.set(xlim=(5e-4, 1), ylim=(-0.75, -0.45), xlabel="current density (A/m²)", ylabel="potential (V)")
a.xaxis.set_minor_locator(NullLocator()); a.set_xticks([1e-3, 1e-2, 0.1, 1], ["0.001", "0.01", "0.1", "1"]); a.set_yticks([-0.7, -0.6, -0.5])
x = np.linspace(0, 40, 50)
Rl = 2.0e-7 / (np.pi * 0.3 * 0.008)
lam = lambda rc: 1 / np.sqrt(Rl * np.pi * 0.3 / rc) / 1e3
c.plot(x, 0.6 * np.exp(-x / lam(1e4)), color=BLUE); c.text(8, 0.45, "good coating", color=BLUE)
x2 = np.linspace(0, 12, 40)
c.plot(x2, 0.6 * np.exp(-x2 / lam(100)), "--", color=RED); c.text(3.6, 0.13, "poor coating", color=RED)
c.axhline(0.30, color=INK, lw=1, ls=":"); c.text(39.5, 0.31, "needed shift", ha="right")
c.set(xlim=(0, 40), ylim=(0, 0.65), xlabel="distance from the drain point (km)", ylabel="cathodic shift (V)")
c.set_xticks([0, 10, 20, 30, 40]); c.set_yticks([0, 0.2, 0.4, 0.6])
save(fig)
