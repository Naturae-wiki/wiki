import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# |z^2 + 2z - 1| along circles |z| = r, with the maximum on each circle.
t = np.linspace(0, 2 * np.pi, 145)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for r, c in ((0.25, INK), (0.5, GREEN), (0.75, BLUE), (1.0, RED)):
    z = r * np.exp(1j * t)
    m = abs(z**2 + 2 * z - 1)
    ax.plot(np.degrees(t), m, color=c, label=f"$r={r:g}$")
    half = t <= np.pi
    k = m[half].argmax()
    ax.plot(np.degrees(t[k]), m[k], "o", color=c, ms=6)
ax.set_xlabel(r"$\theta$ (degrees)")
ax.set_ylabel(r"$|f(re^{i\theta})|$")
ax.set_xticks(range(0, 361, 90))
ax.set_xlim(0, 360)
ax.set_ylim(0, 3.7)
ax.legend(ncol=4, loc="upper center", frameon=False, fontsize=9)
save(fig)
