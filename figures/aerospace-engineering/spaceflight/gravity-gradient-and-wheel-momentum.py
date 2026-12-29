"""Left: gravity-gradient geometry. Middle: a 10 degree slew by a reaction wheel. Right: wheel momentum over days, with unloading."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(11.4, 4.0), gridspec_kw=dict(width_ratios=[0.8, 1.1, 1.1]))

# dumbbell tilted by 25 degrees; z up is the outward vertical, the Earth is below
th = np.radians(25)
u = np.array([np.sin(th), np.cos(th)])
ax.plot([0, 0], [-1.75, 1.75], color=INK, lw=1, ls=":")
ax.plot(*np.array([-u, u]).T, color=INK, lw=4)
ax.plot(*np.array([-u, u]).T, "o", color=INK, ms=13)
ax.plot(0, 0, "o", mfc="white", mec=INK, ms=7)
arrow(ax, u, (0, 0.6), RED)
arrow(ax, -u, (0, -0.6), RED)
s = np.linspace(0, th, 12)
ax.plot(0.62 * np.sin(s), 0.62 * np.cos(s), color=INK, lw=1.2)
ax.text(0.16, 0.75, r"$\theta$", ha="center", fontsize=13)
ax.text(0.55, 1.45, "force", color=RED, va="center")
ax.text(-0.55, -1.45, "force", color=RED, va="center", ha="right")
ax.text(0.65, 0.62, "$z$ axis", va="center")
ax.text(0.06, -1.95, "to the Earth", ha="center", va="center")
ax.set_xlim(-1.5, 1.6)
ax.set_ylim(-2.1, 1.9)
bare(ax)

I, wn, th0 = 100.0, 0.1, 10.0
t = np.linspace(0, 100, 51)
bx.plot(t, th0 * (1 + wn * t) * np.exp(-wn * t), color=INK, label="error, degrees")
bx.plot(t, 10 * I * np.radians(th0) * wn**2 * t * np.exp(-wn * t), color=BLUE, ls="--",
        label="wheel, 0.1 N m s")
bx.set_xlabel("time, s")
bx.set_xticks([0, 50, 100])
bx.set_yticks([0, 5, 10])
bx.set_ylim(0, 11.5)
bx.set_xlim(0, 100)
bx.legend(frameon=False, loc="upper right")

n = np.sqrt(398600e9 / 6871e3**3)
tau = 1.5 * n**2 * 40 * np.sin(np.radians(20))
hm = 4.0
td = hm / tau / 86400
d = 6.0
cx.plot([0, 4], [0, tau * 86400 * 4], color=INK, lw=1, ls=":", label="received")
k = int(d / td)
xs, ys = [], []
for j in range(k + 1):
    xs += [j * td, min((j + 1) * td, d)]
    ys += [0, tau * 86400 * (min((j + 1) * td, d) - j * td)]
cx.plot(xs, ys, color=BLUE, label="stored in wheel")
cx.axhline(hm, color=RED, ls="--", lw=1.2)
cx.text(5.95, hm + 0.15, "wheel limit", color=RED, ha="right", va="bottom")
cx.set_xlim(0, d)
cx.set_ylim(0, 11.5)
cx.set_xticks([0, 2, 4, 6])
cx.set_yticks([0, 5, 10])
cx.set_xlabel("time, days")
cx.set_ylabel("momentum, N m s")
cx.legend(frameon=False, loc="upper left")
fig.tight_layout()
save(fig)
