import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
g, rho0, N2, h = 9.81, 1025.0, 1e-4, 50.0
z = np.array([0.0, -100.0])
a.plot(-rho0 * N2 / g * z, z, color=INK, ls="--", label="before")
m = rho0 * N2 * h / (2 * g)
a.plot([m, m, 2 * m, 4 * m], [0, -h, -h, -100], color=BLUE, label="after stirring to 50 m")
a.set(xlabel=r"density excess (kg/m$^3$)", ylabel="height $z$ (m)", xlim=(0, 1.1), ylim=(-100, 0))
a.legend(loc="lower left", frameon=False)

w = 1e-7
z = np.linspace(-4000, 0, 150)
for kap, col, lab in ((1e-4, RED, r"$10^{-4}$ m$^2$/s"), (2e-5, BLUE, r"$2\times10^{-5}$ m$^2$/s")):
    b.plot(np.exp(w * z / kap), z / 1000, color=col, label=lab)
b.set(xlabel="temperature excess / surface value", ylabel="height $z$ (km)", xlim=(0, 1), ylim=(-4, 0))
b.legend(title="diffusivity", loc="lower right", frameon=False)
save(fig)
