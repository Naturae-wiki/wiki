import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g, R, nu, kappa = 9.81, 1.65, 1e-6, 0.4
# Left: threshold (fit to Shields data by Soulsby and Whitehouse) and line u* = w (Rouse number 2.5), quartz in water.
D = np.logspace(np.log10(3e-5), np.log10(5e-2), 26)
Ds = D * (R * g / nu**2) ** (1 / 3)
uc = np.sqrt((0.30 / (1 + 1.2 * Ds) + 0.055 * (1 - np.exp(-0.02 * Ds))) * R * g * D)
fall = lambda D: R * g * D**2 / (18 * nu + np.sqrt(0.75 * R * g * D**3))
w = fall(D)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.5), gridspec_kw=dict(width_ratios=[1.25, 1]))
ax.loglog(D * 1e3, uc, color=RED, lw=2.4)
ax.loglog(D * 1e3, w, color=BLUE, ls="--")
ax.axhline(0.099, color=INK, lw=1, ls=":")
ax.text(0.033, 0.108, "example river", ha="left", fontsize=10)
ax.text(4.2, 0.036, "threshold of motion", color=RED, fontsize=10)
ax.text(0.085, 0.0036, "settling velocity", color=BLUE, fontsize=10, rotation=0)
ax.text(0.125, 0.042, "suspended", ha="center")
ax.text(7, 0.21, "bed load", ha="center")
ax.text(0.9, 0.0085, "no motion", ha="center")
ax.set_xlim(0.03, 50)
ax.set_ylim(0.003, 0.6)
ax.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
ax.set_yticks([0.01, 0.1], ["0.01", "0.1"])
ax.minorticks_off()
ax.set_xlabel("grain diameter (mm)")
ax.set_ylabel("friction velocity $u_*$ (m/s)")
# Right: Rouse profiles relative to the concentration at 5% of the depth
z = 1 / (1 + np.exp(-np.linspace(np.log(0.05 / 0.95), np.log(0.995 / 0.005), 36)))   # dense near bed and surface
for d, name, ls, col, xy in ((2e-5, "silt\n0.02 mm", "-", BLUE, (0.955, 0.52)), (2e-4, "fine sand\n0.2 mm", "--", OCHRE, (0.24, 0.52)),
                         (1e-3, "coarse sand\n1 mm", "-.", RED, (0.13, 0.15))):
    p = fall(np.array(d)) / kappa / np.sqrt(g * 2 * 5e-4)
    bx.plot(((1 - z) / z * 0.05 / 0.95) ** p, z, color=col, ls=ls)
    bx.text(*xy, name, color=col, fontsize=10, ha="right" if d < 1e-4 else "left", va="center")
bx.set_xlim(0, 1.02)
bx.set_ylim(0, 1)
bx.set_xticks([0, 0.5, 1])
bx.set_yticks([0, 0.5, 1])
bx.set_xlabel("concentration relative to height 0.05")
bx.set_ylabel("height / water depth")
fig.tight_layout()
save(fig)
