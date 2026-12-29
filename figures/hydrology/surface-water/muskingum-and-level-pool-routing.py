import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

I = np.array([50, 100, 220, 350, 400, 350, 270, 200, 150, 110, 80, 60] + [50] * 9, float)
t = 3 * np.arange(len(I))
K, x, dt = 6.0, .2, 3.0
N = 2 * K * (1 - x) + dt
C0, C1, C2 = (dt - 2 * K * x) / N, (dt + 2 * K * x) / N, (2 * K * (1 - x) - dt) / N
O = [50.0]
for i in range(1, len(I)):
    O.append(C0 * I[i] + C1 * I[i - 1] + C2 * O[-1])
# level pool: 4 km2, free spillway O = 1.7 L H^1.5; shorter step for a smooth curve
ds = .5
T = np.arange(0, t[-1] + ds / 2, ds)
J = np.interp(T, t, I)
H = np.linspace(0, 6, 4001)
F = 1.7 * 40 * H ** 1.5
ind = 2 * 4e6 * H / (ds * 3600) + F
h, P = (50 / 68) ** (2 / 3), [50.0]
for i in range(1, len(T)):
    h = np.interp(J[i] + J[i - 1] + 2 * 4e6 * h / (ds * 3600) - P[-1], ind, H)
    P.append(68 * h ** 1.5)
P = np.array(P)
print("lake peak", P.max(), T[P.argmax()], "h", (P.max() / 68) ** (2 / 3) - (50 / 68) ** (2 / 3))
fig, ax = plt.subplots(figsize=(6.6, 4))
ax.plot(t, I, color=INK, label="inflow")
ax.plot(t, O, "o--", color=RED, ms=4, label="river reach (Muskingum)")
ax.plot(T, P, color=BLUE, ls="-.", label="lake (level pool)")
ax.set(xlabel="time (h)", ylabel="discharge (m³/s)", xlim=(0, 60), ylim=(0, 430))
ax.legend()
save(fig)
