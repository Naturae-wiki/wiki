import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig = plt.figure(figsize=(9, 4.6), layout="constrained")
gs = fig.add_gridspec(3, 2, width_ratios=[1.5, 1])
x = np.linspace(0, 1, 50)
z = np.linspace(-1, 0, 20)
X, Z = np.meshgrid(x, z)
# schematic salinity 0-35: position of the front, stratification, sharpness
wedge = 17.5 * (1 + np.tanh((X * 0.95 - 0.05 - (Z + 1) ** 1.0 * 0.95) / 0.11))
partial = 17.5 * (1 + np.tanh((X - 0.33 - 0.38 * (Z + 0.5) - 0.08 * np.tanh(5 * (Z + 0.5))) / 0.33))
mixed = 17.5 * (1 + np.tanh((X - 0.5 - 0.02 * (Z + 0.5)) / 0.38))
for i, (s, name) in enumerate([(wedge, "salt wedge"), (partial, "partially mixed"), (mixed, "well mixed")]):
    ax = fig.add_subplot(gs[i, 0])
    ax.contour(X, Z, s, levels=[5, 10, 15, 20, 25, 30], colors=BLUE, linewidths=1.2)
    ax.set_xlim(0, 1)
    ax.set_ylim(-1, 0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylabel("depth")
    ax.set_title(name, fontsize=10, loc="left")
    if i == 2:
        ax.set_xlabel("river  →  sea")
ax = fig.add_subplot(gs[:, 1])
g, rho, A, h = 9.81, 1025, 0.002, 10
rx = 7.6e-4 * rho * 30 / 6e4
sig = np.linspace(-1, 0, 60)
ue = 100 * g * rx * h**3 / (48 * rho * A) * (1 - 9 * sig**2 - 8 * sig**3)
ur = 2 * 1.5 * (1 - sig**2)
ax.axvline(0, color=INK, lw=0.8)
ax.plot(ue, sig * h, "--", color=RED, label="density only")
ax.plot(ue + ur, sig * h, color=BLUE, label="with river")
ax.set_ylim(-10, 0)
ax.set_xlim(-4, 8)
ax.set_xlabel("mean current (cm/s), + seaward")
ax.set_ylabel("$z$ (m)")
ax.legend(loc="lower right")
save(fig)
