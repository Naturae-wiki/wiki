"""AM with index 0.5 and 1.5 for a sine message, and the line spectrum for index 0.5."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, ax = plt.subplots(3, 1, figsize=(8, 7.6), gridspec_kw=dict(height_ratios=[1, 1.25, 1]))
t = np.linspace(0, 1.5, 217)  # message periods; 12 carrier cycles per period
for a, mu in zip(ax, (0.5, 1.5)):
    g = 1 + mu * np.cos(2 * np.pi * t)
    a.plot(t, g * np.cos(24 * np.pi * t), color=INK, lw=0.8)
    z = np.arccos(-2 / 3) / (2 * np.pi)  # zeros of 1 + 1.5 cos
    u = np.sort(np.r_[np.linspace(0, 1.5, 61), z, 1 - z, 1 + z])
    e = 1 + mu * np.cos(2 * np.pi * u)
    if mu > 1:
        a.plot(u, abs(e), color=RED, lw=2.6)
    a.plot(u, e, "--", color=BLUE, lw=1.8)
    a.axhline(0, color=INK, lw=0.5)
    a.set(xlim=(0, 1.5), ylabel="$s/A_c$", xticks=[0, 0.5, 1, 1.5])
    a.set_title(rf"$\mu = {mu}$", loc="left")
ax[0].set_ylim(-1.8, 1.8)
ax[1].set_ylim(-2.8, 2.8)
ax[0].text(0.5, 1.15, r"$1+\mu x$", color=BLUE, ha="center")
ax[1].text(0.5, 1.0, "envelope", color=RED, ha="center")
ax[1].text(0.5, -1.35, r"$1+\mu x$", color=BLUE, ha="center")
ax[0].set_xticklabels([])
ax[1].set_xlabel(r"time $\times\ f_m$")
f, A = [-1, 0, 1], [0.25, 1, 0.25]
ax[2].vlines(f, 0, A, color=INK, lw=3)
ax[2].text(0.05, 0.92, "carrier")
ax[2].text(-1, 0.31, "lower", ha="center")
ax[2].text(1, 0.31, "upper", ha="center")
ax[2].set(xlim=(-2, 2), ylim=(0, 1.15), ylabel="amplitude $/A_c$", xlabel="frequency",
          xticks=f, xticklabels=["$f_c-f_m$", "$f_c$", "$f_c+f_m$"], yticks=[0, 0.25, 0.5, 1])
fig.tight_layout()
save(fig)
