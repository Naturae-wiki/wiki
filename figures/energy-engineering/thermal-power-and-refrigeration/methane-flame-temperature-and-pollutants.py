"""Methane-air flame temperature and equilibrium NO and CO against equivalence ratio. Used by content/energy-engineering/thermal-power-and-refrigeration/combustion.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, save  # noqa: E402

# Adiabatic flames, reactants at 298 K, 1 bar. Equilibrium of CO2, H2O, O2, N2, CO, H2, OH, H, O, NO
# from element balances and polynomial fits of the thermodynamic tables (mole fractions in ppm).
phi = [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6, 1.68]
T = [1479, 1573, 1665, 1753, 1837, 1918, 1996, 2068, 2133, 2188, 2225, 2231, 2209, 2174, 2135, 2096, 2056, 1978, 1904, 1831, 1775]
NO = [743.0, 1090.0, 1500.0, 1950.0, 2380.0, 2780.0, 3070.0, 3190.0, 3070.0, 2640.0, 1880.0, 1040.0, 490.0, 233.0, 116.0, 60.3, 32.2, 9.78, 3.09, 0.99, 0.397]
CO = [0.56, 2.55, 9.54, 30.5, 85.7, 218.0, 509.0, 1110.0, 2310.0, 4610.0, 8950.0, 16400.0, 26100.0, 36000.0, 45200.0, 53500.0, 60900.0, 73600.0, 84100.0, 93100.0, 99400.0]
phic = [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1]
Tc = [1481, 1576, 1669, 1759, 1847, 1932, 2015, 2096, 2174, 2251, 2326]

fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.2), sharex=True)
a.plot(phic, Tc, color=RED, ls="--")
a.plot(phi, T, color=INK)
a.text(0.93, 2290, "complete burning", color=RED, fontsize=9, ha="right")
a.text(1.23, 2140, "with dissociation", fontsize=9)
for ax in (a, b):
    ax.axvline(1, color=INK, lw=0.7, ls=":")
    for x in (0.5, 1.68):
        ax.axvline(x, color=INK, lw=1, ls="-.")
a.text(0.52, 2370, "lean limit", fontsize=9)
a.text(1.66, 2370, "rich limit", fontsize=9, ha="right")
a.set(ylim=(1400, 2450), ylabel="flame temperature (K)")
b.plot(phi, NO, color=BLUE)
b.plot(phi, CO, color=RED, ls="--")
b.text(0.66, 4200, "NO", color=BLUE, fontsize=10)
b.text(1.3, 25000, "CO", color=RED, fontsize=10)
b.set_yscale("log")
b.set(xlim=(0.45, 1.73), ylim=(1, 3e5), xlabel=r"equivalence ratio $\phi$", ylabel="equilibrium (ppm)", yticks=[1, 100, 1e4])
b.minorticks_off()
fig.tight_layout()
save(fig)
