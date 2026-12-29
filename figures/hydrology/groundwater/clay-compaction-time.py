import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

S, Kv = 1.05e-3, 2.38e-4                 # 1/m, m/yr
t = np.linspace(0, 10, 120) ** 2         # yr
fig, ax = plt.subplots(figsize=(6, 3.6))
n = 2 * np.arange(400) + 1
for b, c, x, y in ((3, BLUE, 1.5, 90), (6, GREEN, 32, 82), (10, RED, 50, 65)):
    T = t / (S * (b / 2) ** 2 / Kv)
    U = 100 * (1 - (8 / (np.pi * n) ** 2 * np.exp(-np.outer(T, (n * np.pi) ** 2 / 4))).sum(axis=1))
    ax.plot(t, U, color=c)
    ax.text(x, y, f"{b} m", color=c)
ax.set_xlabel("time after the fall of head (years)")
ax.set_ylabel("share of final compaction (%)")
ax.set_xlim(0, 100)
ax.set_ylim(0, 104)
save(fig)
