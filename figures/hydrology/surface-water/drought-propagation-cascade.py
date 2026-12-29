import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Model: rain halved for 12 months, then two linear stores in series (exact solution)
D, TS, TG = 12.0, 3.0, 12.0


def step(t):
    """Response of the two stores to a unit step switched on at t = 0."""
    t = np.maximum(t, 0)
    soil = 1 - np.exp(-t / TS)
    gw = 1 - (TG * np.exp(-t / TG) - TS * np.exp(-t / TS)) / (TG - TS)
    return soil, gw


t = np.linspace(-3, 48, 180)
soil = -50 * (step(t)[0] - step(t - D)[0])
gw = -50 * (step(t)[1] - step(t - D)[1])

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.fill_between([0, D], -50, 0, color=OCHRE, alpha=0.18, lw=0)
ax.plot([-3, 0, 0, D, D, 48], [0, 0, -50, -50, 0, 0], color=OCHRE, label="rainfall")
ax.plot(t, soil, color=GREEN, label="soil moisture (3 months)")
ax.plot(t, gw, color=BLUE, label="baseflow (12 months)")
ax.axhline(-20, color=INK, lw=1, ls=":")
ax.text(48, -19.3, "threshold", ha="right", va="bottom", fontsize=9)
ax.set_xlim(-3, 48)
ax.set_ylim(-55, 5)
ax.set_xticks(range(0, 49, 6))
ax.set_xlabel("time since the rain began to fail (months)")
ax.set_ylabel("anomaly (% of normal)")
ax.legend(loc="lower right", frameon=False)
save(fig)
if __name__ == "__main__":
    u = np.linspace(0, 60, 600001)
    for k in (0, 1):
        a = -50 * (step(u)[k] - step(u - D)[k])
        b = u[a <= -20]
        print(a.min(), u[a.argmin()], b[0], b[-1], b[-1] - b[0])
