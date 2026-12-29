"""Left: sketch of pressure-temperature regimes with linear geotherms. Right: computed peak temperature beside a dyke."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

from math import erf, log, sqrt

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(wspace=0.5, width_ratios=[1.15, 1]))

# left: pressure = rho g z with rho = 2800 kg/m3, geotherms starting at 0 C
T = np.array([0, 1000])
for grad, lab, xy, rot in ((8, "8 °C/km", (245, 0.97), 60), (25, "25 °C/km", (770, 0.92), 32), (100, "100 °C/km", (720, 0.245), 8)):
    a.plot(T, T / grad * 1e3 * 2800 * 9.81 / 1e9, color=INK, lw=1, ls="--")
    a.text(*xy, lab, fontsize=9, rotation=rot, ha="center", va="center")
a.axvspan(0, 150, color=INK, alpha=0.10, lw=0)
a.text(75, 0.85, "diagenesis", rotation=90, ha="center", va="center", fontsize=10)
for x, y, s, c in ((560, 0.06, "contact", RED), (265, 0.17, "burial", OCHRE), (500, 0.80, "collision", GREEN), (275, 1.42, "subduction", BLUE)):
    a.text(x, y, s, color=c, ha="center", va="center", fontsize=11)
a.set(xlim=(0, 900), ylim=(0, 1.6), xlabel="Temp. (°C)", ylabel="Pressure (GPa)", xticks=[0, 300, 600, 900], yticks=[0, 0.5, 1])
s = a.secondary_yaxis("right", functions=(lambda p: p * 1e6 / (2800 * 9.81), lambda z: z * 2800 * 9.81 / 1e6))
s.set_yticks([20, 40]); s.set_ylabel("Depth (km)"); s.spines["right"].set_visible(True)

# right: dyke of unit width, 1100 C, in rock at 100 C; r = distance from the contact
def peak(r):
    x = 0.5 + r
    t = 0.5 * x / log((x + 0.5) / (x - 0.5))
    return 100 + 500 * (erf((0.5 - x) / (2 * sqrt(t))) + erf((0.5 + x) / (2 * sqrt(t))))

r = 3 * np.linspace(0.01, 1, 40) ** 2
b.plot(r, [peak(v) for v in r], color=RED)
b.axhspan(150, 200, color=INK, alpha=0.15, lw=0)
b.annotate("150 to 200", (0.45, 175), (0.06, 55), fontsize=9, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8), va="center")
for v in (0.5, 1, 2):
    b.plot(v, peak(v), "o", color=INK, ms=5)
    b.text(v + 0.06, peak(v) + 18, f"{peak(v):.0f}", fontsize=9)
b.set(xlim=(0, 3), ylim=(0, 650), xlabel="Distance (widths)", ylabel="Peak temp. (°C)", xticks=[0, 1, 2, 3], yticks=[0, 300, 600])
save(fig)
