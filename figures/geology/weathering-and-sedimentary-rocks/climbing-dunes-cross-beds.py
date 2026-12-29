import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Dunes migrating to the right while the bed rises: the trough climbs at angle zeta, set thickness = L tan(zeta).
fig, axs = plt.subplots(1, 2, figsize=(10, 2.9))
L, H = 10.0, 1.0
lee = H / np.tan(np.radians(30))


def prof(x):
    u = np.mod(x, L)
    return np.where(u < L - lee, H * u / (L - lee), H * (L - u) / lee)


for ax, rise, title in ((axs[0], 0.25, "bed rises 2.5 cm per metre of migration"), (axs[1], 0.6, "bed rises 6 cm per metre of migration")):
    x = np.linspace(0, 30, 601)
    step, n = 1.0, 170                         # metres of migration between drawn surfaces
    tan = rise / L
    final = prof(x)
    # surface k steps before the present one
    surf = [prof(x + k * step) - k * step * tan for k in range(n)]
    keep = final.copy()
    kx = np.sort(np.r_[np.arange(4) * L, np.arange(1, 4) * L - lee])
    ax.fill(np.r_[kx, 30, 0], np.r_[prof(kx), -1.75, -1.75], fc="#f0e4ca", ec="none")
    px, py = [], []
    for k, z in enumerate(surf):
        # erosion by every later surface removes what lies above it
        vis = z <= keep + 1e-9
        u = np.mod(x + k * step, L)
        leeside = u >= L - lee
        y = np.where(vis & leeside & (z > -2.1), z, np.nan)
        idx = np.where(np.isfinite(y))[0]
        for seg in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1):
            if len(seg) > 1:
                px += [*x[seg[[0, -1]]].round(2), np.nan]
                py += [*y[seg[[0, -1]]].round(3), np.nan]
        keep = np.minimum(keep, z)
    ax.plot(px, py, color=INK, lw=0.7)
    # set boundaries: path of the troughs
    for j in range(-2, 16):
        xt = np.linspace(j * L - 140, j * L, 2)
        ax.plot(xt, (xt - j * L) * tan, color=RED, lw=1.5)
    ax.plot(kx, prof(kx), color=INK, lw=1.8)
    ax.set_xlim(0, 30); ax.set_ylim(-1.75, 1.9)
    ax.set_aspect(2.4); ax.axis("off")
    ax.set_title(title, fontsize=11)
    arrow(ax, (1, 1.55), (5, 0), color=BLUE); ax.text(6.4, 1.55, "flow", color=BLUE, va="center")
fig.tight_layout()
save(fig)
