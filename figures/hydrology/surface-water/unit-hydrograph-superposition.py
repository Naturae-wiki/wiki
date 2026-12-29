import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

u = np.array([0, 10, 30, 25, 15, 10, 6, 3, 1, 0.0])
P = [0.5, 2.0, 1.0]
Q = np.convolve(P, u)
fig, (ar, ax) = plt.subplots(2, 1, figsize=(6.4, 4.6), sharex=True, gridspec_kw=dict(height_ratios=[1, 3]))
for k, (p, c, ls) in enumerate(zip(P, (GREEN, RED, BLUE), ("-.", "--", ":"))):
    ar.bar(k + .5, p, .92, color=c)
    ar.text(k + .5, p + .12, f"{p}", ha="center", color=c, fontsize=10)
    ax.plot(np.arange(len(u)) + k, p * u, color=c, ls=ls, label=f"{p} cm in hour {k + 1}")
ar.set(ylabel="excess (cm)", ylim=(0, 2.7))
ax.plot(np.arange(len(Q)), Q, "o-", color=INK, ms=4, label="sum")
ax.set(xlabel="time (h)", ylabel="direct runoff (m³/s)", xlim=(0, 12), ylim=(0, 95))
ax.legend()
fig.tight_layout()
save(fig)
