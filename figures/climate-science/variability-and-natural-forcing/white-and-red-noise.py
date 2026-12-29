import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# AR(1) (discrete Hasselmann model): x_t = a x_{t-1} + sqrt(1-a^2) e_t, same shocks e_t
rng = np.random.default_rng(7)
n = 120
e = rng.standard_normal(n)
a = 0.8
x = np.zeros(n)
x[0] = e[0]
for t in range(1, n):
    x[t] = a * x[t - 1] + np.sqrt(1 - a**2) * e[t]
f = np.geomspace(0.005, 0.5, 90)
S = (1 - a**2) / (1 - 2 * a * np.cos(2 * np.pi * f) + a**2)

fig = plt.figure(figsize=(8, 4.2))
g = fig.add_gridspec(2, 2, width_ratios=[1.6, 1], hspace=0.35, wspace=0.42)
ax1, ax2, ax3 = fig.add_subplot(g[0, 0]), fig.add_subplot(g[1, 0]), fig.add_subplot(g[:, 1])
yr = np.arange(n)
for ax, y, c, s in ((ax1, e, BLUE, "white noise"), (ax2, x, RED, "red noise, $a=0.8$")):
    ax.plot(yr, y, color=c, lw=1)
    ax.axhline(0, color=INK, lw=0.6)
    ax.set_ylim(-3.4, 4.4)
    ax.set_xlim(0, n)
    ax.text(3, 3.3, s, color=c, fontsize=10)
    ax.set_ylabel("anomaly")
ax2.set_xlabel("time (years)")
ax3.loglog(f, np.ones_like(f), color=BLUE)
ax3.loglog(f, S, color=RED)
ax3.text(0.12, 1.25, "white", color=BLUE)
ax3.text(0.045, 4.2, "red", color=RED)
ax3.set_xlabel("frequency (cycles per year)")
ax3.set_ylabel("relative power")
ax3.set_xlim(0.005, 0.5)
ax3.set_ylim(0.08, 15)
save(fig)
