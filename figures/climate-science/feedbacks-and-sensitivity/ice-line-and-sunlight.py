"""Ice line of the Budyko model against sunlight Q/343: A = 202, B = 1.9, Ch = 3.04,
albedos 0.32 and 0.62, ice-line temperature -10 C, average albedo at the ice line."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A, B, C, w, s = 202, 1.9, 3.04, 0.32, 0.62


def Q(e):
    abar = s - (s - w) * (1.241 * e - 0.241 * e**3)
    return ((B + C) * -10 + A + C * A / B) / ((1.241 - 0.723 * e**2) * (1 - (s + w) / 2) + C / B * (1 - abar))


e = np.linspace(0, 1, 2001)
q, lat = Q(e) / 343, np.degrees(np.arcsin(e))
i = q.argmin()
print(q[i] * 343, q[i], lat[i], q[0], q[-1])
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(q[: i + 1 : 14], lat[: i + 1 : 14], color=RED, ls="--")
k = np.append(np.arange(i, 1980, 14), np.arange(1980, 2001, 2))
ax.plot(q[k], lat[k], color=BLUE)
ax.plot([0.9, 1.11], [0, 0], color=BLUE, lw=3, clip_on=False)
ax.axvline(1, color=INK, lw=1, ls=":")
for x, y, f in ((1, 71.6, INK), (1, 14.2, "white"), (1, 0, INK)):
    ax.plot(x, y, "o", ms=8, mfc=f, mec=INK, zorder=5, clip_on=False)
arrow(ax, (q[i], 35), (0, -31), lw=1.5)
ax.text(1.012, 68, "small ice cap")
ax.text(1.05, 14, "unstable", color=RED)
ax.text(1.012, 3, "all ice")
ax.text(0.903, 20, "ice reaches\nequator")
ax.set(xlabel="sunlight relative to 343 W/m$^2$", ylabel="latitude of the ice line (°)", xlim=(0.9, 1.11), ylim=(0, 90))
ax.set_xticks([0.9, 0.95, 1, 1.05, 1.1])
fig.tight_layout()
save(fig)
