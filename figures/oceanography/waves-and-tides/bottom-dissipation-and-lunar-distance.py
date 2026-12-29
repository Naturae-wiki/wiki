import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7), constrained_layout=True)
u = np.logspace(-2, 0.4, 2)
D = 1025 * 2.5e-3 * 4 / (3 * np.pi) * u**3
a.loglog(u, D, color=BLUE)
for v, lab, ha, dx in ((0.02, "2 cm/s", "left", 1.25), (1.0, "1 m/s", "right", 0.8)):
    d = 1025 * 2.5e-3 * 4 / (3 * np.pi) * v**3
    a.plot(v, d, "o", color=RED)
    a.text(v * dx, d, lab, color=RED, ha=ha, va="center")
    print(v, d)
a.set(xlabel="amplitude of tidal current (m/s)", ylabel="dissipation (W/m²)", xlim=(0.01, 2.6), ylim=(7e-7, 40))
# Right: distance of the Moon in the past
a0, rate = 384.4, 38.3e-3  # thousand km; thousand km per Myr = 38.3 km/Myr
T = 2 / 13 * a0 / rate
t = T * (1 - np.linspace(0, 1, 50)**3)
b.plot(t / 1e3, a0 * (1 - t / T)**(2 / 13), color=BLUE)
b.plot([0, 1.7], [a0, a0 - rate * 1700], color=INK, ls=":", lw=1.2)
d = a0 - 21.7e-3 * 620
b.errorbar(0.62, d, yerr=3.1e-3 * 620, fmt="o", color=RED, ms=5, capsize=3)
b.text(0.67, d + 6, "tidal rhythmites", color=RED)
b.text(1.05, 262, "constant\nfriction", color=BLUE, ha="center")
b.text(1.02, 350, "constant rate", color=INK)
b.set(xlabel="time before present (Gyr)", ylabel="distance (1000 km)", xticks=[0, 0.5, 1, 1.5], xlim=(0, 1.7), ylim=(200, 400))
print(T, d)
a.minorticks_off()
save(fig)
