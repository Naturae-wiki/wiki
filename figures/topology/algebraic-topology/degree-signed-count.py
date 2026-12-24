import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 2 * np.pi, 160)
phi = lambda s: 2 * s + 3 * np.sin(s)
s = 1.5
for _ in range(50):
    s = 1.5 * np.sin(s)
print("s", s, "slope", 2 - 3 * np.cos(s))
fig, ax = plt.subplots(figsize=(5.4, 3.8))
for k in range(3):
    ax.axhline(2 * np.pi * k, color=INK, lw=0.8, ls="--", alpha=0.6)
ax.plot(t, phi(t), color=BLUE, lw=2)
for x, sg in [(0, 1), (np.pi - s, 1), (np.pi, -1), (np.pi + s, 1)]:
    ax.plot(x, phi(x), "o", color=GREEN if sg > 0 else RED, ms=7, zorder=5)
    ax.annotate("+1" if sg > 0 else "−1", (x, phi(x)), xytext=(6, 9) if sg < 0 else ((12, 3) if x == 0 else (8, -14)),
                textcoords="offset points", color=GREEN if sg > 0 else RED)
ax.set_xticks([0, np.pi, 2 * np.pi], ["0", r"$\pi$", r"$2\pi$"])
ax.set_yticks([0, 2 * np.pi, 4 * np.pi], ["0", r"$2\pi$", r"$4\pi$"])
ax.set_xlabel(r"$\theta$")
ax.set_ylabel(r"$\varphi(\theta)$")
save(fig)
