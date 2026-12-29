import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = 9.81
# linear shallow-water equations over an ocean 4000 m deep, a slope and a shelf 100 m deep
dx = 1000.0
x = np.arange(-800e3, 1200e3, dx)
h = np.interp(x, [0, 850e3, 1000e3, 1200e3], [4000, 4000, 100, 100])
s = 40e3
eta = np.exp(-((x - 400e3) / s)**2)
hu = np.interp(x[0] - dx / 2 + np.arange(len(x) + 1) * dx, x, h)
u = np.zeros(len(x) + 1)
dt = 0.9 * dx / np.sqrt(g * 4000)
snap = {0: eta.copy()}
u[1:-1] = -0.5 * dt * g * np.diff(eta) / dx
t = 0.0
for goal in (30 * 60, 75 * 60):
    while t < goal:
        eta -= dt * np.diff(hu * u) / dx
        t += dt
        u[1:-1] -= dt * g * np.diff(eta) / dx
    snap[goal // 60] = eta.copy()
    print(goal / 60, eta.max(), x[eta.argmax()] / 1e3)
fig, ax = plt.subplots(3, 1, figsize=(7.5, 5), sharex=True, constrained_layout=True,
                       gridspec_kw=dict(height_ratios=[1, 1, 1]))
sel = slice(800, None, 7)
late = np.r_[800:1780:14, 1780:1850:2, 1850:2000:15]
for t0, col, ls in ((0, INK, ":"), (30, BLUE, "-")):
    ax[0].plot(x[sel] / 1e3, snap[t0][sel], color=col, ls=ls)
ax[0].text(455, 0.85, "start")
ax[0].text(20, 0.62, "30 min", color=BLUE)
ax[1].plot(x[late] / 1e3, snap[75][late], color=RED)
ax[1].text(20, 0.75, "75 min", color=RED)
for q in ax[:2]:
    q.set(ylabel="surface (m)", ylim=(-0.75, 1.6))
    q.axhline(0, color=INK, lw=0.5)
xb = np.array([0, 850e3, 1000e3, 1200e3])
ax[2].fill_between(xb / 1e3, -4.4, -np.interp(xb, x, h) / 1e3, color=OCHRE, alpha=0.5, lw=0)
ax[2].fill_between(xb / 1e3, -np.interp(xb, x, h) / 1e3, 0, color=BLUE, alpha=0.2, lw=0)
ax[2].set(ylabel="depth (km)", ylim=(-4.4, 0.2), xlim=(0, 1199), xlabel="distance (km)")
save(fig)
