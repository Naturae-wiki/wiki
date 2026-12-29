import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = 9.81
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
for U, col in ((10, GREEN), (15, OCHRE), (20, RED)):
    H_full = 0.0214 * U**2
    X_full = (H_full / 4)**2 * g / (1.6e-7 * U**2)
    X = np.linspace(0, X_full, 80)
    a.plot(X / 1e3, 4 * np.sqrt(1.6e-7 * U**2 * X / g), color=col)
    a.plot([X_full / 1e3, 1000], [H_full, H_full], color=col, ls="--", lw=1.4)
    a.text(985, H_full + 0.15, f"{U} m/s", color=col, ha="right")
a.set(xlabel="fetch (km)", ylabel="significant wave height (m)", xlim=(0, 1000), ylim=(0, 10))

for D, col in ((2000, BLUE), (5000, OCHRE), (8000, RED)):
    T = np.linspace(10, 20, 80)
    b.plot(4 * np.pi * D * 1e3 / (g * T) / 86400, T, color=col, label=f"{D} km")
b.set(xlabel="days since the storm", ylabel="period of arriving swell (s)", xlim=(0, 12), ylim=(9.5, 20.5))
b.legend(title="distance", loc="upper right", frameon=False)
save(fig)
