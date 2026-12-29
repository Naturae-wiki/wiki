import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

u = np.linspace(0, 500, 40)
fig, a = plt.subplots(figsize=(6.4, 3.8), layout="constrained")
for rho, ls, col, n in ((8700, "-", RED, "nickel superalloy, 8700 kg/m³"), (4430, "--", BLUE, "Ti-6Al-4V, 4430 kg/m³")):
    a.plot(u, 0.5 * rho * u**2 * (1 - 0.75**2) / 1e6, ls, color=col, label=n)
    a.plot(400, 0.5 * rho * 400**2 * (1 - 0.75**2) / 1e6, "o", color=INK)
a.legend(loc="upper left", frameon=False)
a.set(xlim=(0, 500), ylim=(0, 500), xlabel="tip speed (m/s)", ylabel="mean stress at the root (MPa)")
save(fig)
