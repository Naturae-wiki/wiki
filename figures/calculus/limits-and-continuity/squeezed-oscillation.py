import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# equal steps in 1/x follow the oscillation with few points
x = 1 / np.concatenate([np.linspace(2, 6, 40, endpoint=False), np.linspace(6, 50, 155)])
y = x * np.sin(1 / x)

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.axhline(0, color=INK, lw=0.7)
ax.plot([-0.5, 0, 0.5], [0.5, 0, 0.5], color=RED)
ax.plot([-0.5, 0, 0.5], [-0.5, 0, -0.5], color=RED)
ax.plot(x, y, color=BLUE, lw=1.4)
ax.plot(-x, y, color=BLUE, lw=1.4)
ax.text(0.27, 0.36, "$|x|$", color=RED, ha="right")
ax.text(0.27, -0.42, "$-|x|$", color=RED, ha="right")
ax.text(0.37, 0.05, r"$x\,\sin(1/x)$", color=BLUE, ha="left")
ax.set_xlim(-0.5, 0.5)
ax.set_ylim(-0.5, 0.5)
ax.set_xlabel("$x$")
save(fig)
