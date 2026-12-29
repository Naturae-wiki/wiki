import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 4.2))
t = np.linspace(0, 0.995, 120)
for v in (0.02, 0.08, 0.18, 0.32, 0.5):
    x = np.sqrt(2 * v / np.tanh(1 - t))
    for s in (1, -1):
        ax.plot(t, s * np.where(x < 1.6, x, np.nan), color=BLUE, lw=0.9)
    if v < 0.5:
        ax.text(-0.02, np.sqrt(2 * v / np.tanh(1)), f"{v}", color=BLUE, fontsize=8, ha="right", va="center")
s = np.linspace(0, 1, 60)
for x0 in (1.3, 0.7, -0.7, -1.3):
    ax.plot(s, x0 * np.cosh(1 - s) / np.cosh(1), color=RED, lw=2.4)
ax.text(-0.02, 1.52, "$V$", color=BLUE, ha="right", va="center")
ax.set(xlim=(-0.12, 1.02), ylim=(-1.6, 1.6), xlabel="time $t$", ylabel="state $x$")
save(fig)
