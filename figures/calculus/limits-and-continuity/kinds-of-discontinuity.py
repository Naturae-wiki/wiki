import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 3, figsize=(8.4, 3))

a = axs[0]
a.plot([0, 2], [1, 3], color=BLUE)
a.plot(1, 2, "o", mfc="white", mec=BLUE, ms=6)
a.plot(1, 3, "o", color=BLUE, ms=6)
a.set_xlim(0, 2)
a.set_ylim(0.8, 3.4)
a.set_xlabel("removable")

a = axs[1]
for k in range(1, 4):
    a.plot([k, k + 1], [k, k], color=RED)
    a.plot(k, k, "o", color=RED, ms=6)
    a.plot(k + 1, k, "o", mfc="white", mec=RED, ms=6)
a.set_xlim(0.7, 4.3)
a.set_ylim(0.5, 3.5)
a.set_xticks([1, 2, 3, 4])
a.set_yticks([1, 2, 3])
a.set_xlabel("jump")

a = axs[2]
x = 1 / np.concatenate([np.linspace(1 / 0.6, 5, 40, endpoint=False), np.linspace(5, 1 / 0.03, 150)])
a.plot(x, np.sin(1 / x), color=GREEN, lw=1.3)
a.plot(-x, -np.sin(1 / x), color=GREEN, lw=1.3)
a.set_xlim(-0.6, 0.6)
a.set_ylim(-1.2, 1.2)
a.set_xlabel("essential")
fig.tight_layout()
save(fig)
