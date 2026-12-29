import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

Sy, a = 0.20, 0.008                       # specific yield; recession constant, 1/day
events = [(60, 0.040), (150, 0.020)]      # start day, recharge in m, applied over 5 days
dt, days = 0.05, 240
t = np.arange(0, days + dt, dt)


def level(evs):
    h = np.empty_like(t)
    h[0] = 1.0
    for i in range(1, len(t)):
        rain = sum(R / 5 for d, R in evs if d <= t[i - 1] < d + 5)
        h[i] = h[i - 1] * np.exp(-a * dt) + rain * dt / Sy
    return h


h, h0, h1 = level(events), level([]), level(events[:1])
fig, ax = plt.subplots(figsize=(6, 3.6))
k = 20
ax.plot(t[::k], h[::k], color=BLUE, label="water table")
for ref, d0, d1, peak, name in ((h0, 60, 95, 65, "first rise"), (h1, 150, 185, 155, "second rise")):
    m = (t >= d0) & (t <= d1)
    ax.plot(t[m][::k], ref[m][::k], color=RED, ls="--", label="extended recession" if d0 == 60 else None)
    i = int(round(peak / dt))
    ax.annotate("", (peak, h[i]), (peak, ref[i]), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
    print(name, h[i] - ref[i], (h[i] - ref[i]) * Sy)
    ax.text(peak + 2, h[i] + 0.02, rf"$\Delta h$ = {h[i] - ref[i]:.2f} m", va="bottom", ha="left")
ax.set_xlabel("time (days)")
ax.set_ylabel("level above the stream (m)")
ax.set_ylim(0.2, 1.1)
ax.set_xlim(0, days)
ax.legend(loc="lower left")
save(fig)
