import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Threshold friction velocity (Bagnold's balance with a cohesion term) and settling velocity in air.
g, rho_s, rho, nu = 9.81, 2650.0, 1.2, 1.5e-5
AN, gamma = 0.0123, 3e-4
R = (rho_s - rho) / rho
d = np.logspace(-5, np.log10(3e-3), 30)
ut = np.sqrt(AN * (R * g * d + gamma / (rho * d)))
w = R * g * d**2 / (18 * nu + np.sqrt(0.75 * R * g * d**3))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw=dict(width_ratios=[1.1, 1]))
mm = d * 1e3
ax.loglog(mm, ut, color=RED, lw=2.2)
ax.loglog(mm, w, color=BLUE, lw=2, ls="--")
ax.set_xlim(0.01, 3)
ax.set_ylim(0.05, 3)
ax.set_xticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
ax.set_yticks([0.1, 1], ["0.1", "1"])
ax.minorticks_off()
ax.set_xlabel("grain diameter (mm)")
ax.set_ylabel("speed (m/s)")
ax.text(0.7, 0.29, "threshold\nfriction velocity", color=RED, ha="left", va="center")
ax.text(0.033, 0.068, "settling velocity", color=BLUE, ha="left", va="center")
ax.text(0.022, 1.3, "suspension", ha="center", style="italic")
ax.text(0.36, 0.72, "saltation\nand creep", ha="center", va="center", style="italic")
ax.text(0.1, 0.12, "no motion", ha="center", style="italic")

# Sketch of the three modes of transport
rng = np.random.default_rng(3)
xs = np.arange(0.2, 10, 0.6)
bx.scatter(xs, np.full_like(xs, -0.25), s=190, facecolor="#e6dcc8", edgecolor=INK, lw=0.8)
for x0, h, L in ((0.5, 1.5, 3.3), (3.8, 1.9, 3.9)):
    t = np.linspace(0, 1, 15)
    x = x0 + L * t**1.45
    y = 0.05 + 4 * h * t * (1 - t)
    bx.plot(x, y, color=RED, lw=1.6, ls="--")
    i = 7
    bx.scatter([x[i]], [y[i]], s=70, color=RED, zorder=3)
arrow(bx, (7.45, 0.6), (0.25, -0.5), color=RED, lw=1.6)
bx.plot([7.8, 8.05, 8.3], [0.1, 0.55, 0.1], color=RED, lw=1, ls=":")
bx.text(3.9, 2.45, "saltation", color=RED, ha="center")
bx.scatter([9.0], [0.22], s=330, facecolor=OCHRE, edgecolor=INK, zorder=3)
arrow(bx, (9.45, 0.22), (0.75, 0), color=INK, lw=1.5)
bx.text(9.1, 0.85, "creep", ha="center")
px, py = rng.uniform(0.3, 9.8, 14), rng.uniform(3.7, 5.2, 14)
bx.scatter(px, py, s=5, color=BLUE)
bx.text(5, 3.1, "suspension", color=BLUE, ha="center")
arrow(bx, (0.4, 5.75), (3, 0), color=INK, lw=2)
bx.text(3.7, 5.75, "wind", va="center")
bx.set_xlim(-0.1, 10.4)
bx.set_ylim(-0.8, 6.1)
bx.axis("off")
fig.tight_layout()
save(fig)
