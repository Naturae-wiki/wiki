import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = np.arange(1, 31)
m = 200000
t = (np.arange(m) + 0.5) * np.pi / m
L = [np.mean(np.abs(np.sin((k + 0.5) * t) / np.sin(t / 2))) for k in n]
fig, ax = plt.subplots(figsize=(5.4, 3.5))
ax.plot(n, L, "o", color=BLUE, ms=4)
ax.plot(n, 4 / np.pi**2 * np.cumsum(1 / n), color=RED)
ax.text(20, 2.18, "$L_N$", color=BLUE)
ax.text(20, 1.12, "lower bound", color=RED)
ax.set_xlabel("$N$")
ax.set_ylim(0, 3)
save(fig)
print(L[0], 1/3 + 2*3**.5/np.pi, L[9], 4/np.pi**2*sum(1/n[:10]))
