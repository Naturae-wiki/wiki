import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[3.0, 0.0], [4.0, 5.0]])
v1, v2 = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
t = np.linspace(0, 2 * np.pi, 121)
c = np.array([np.cos(t), np.sin(t)])
e = A @ c
fig, axes = plt.subplots(1, 2, figsize=(7.6, 4.2))
for ax, L, tick in ((axes[0], 1.7, 1), (axes[1], 7.2, 5)):
    ax.plot([-L, L], [0, 0], color="#bbb5ac", lw=0.8)
    ax.plot([0, 0], [-L, L], color="#bbb5ac", lw=0.8)
    ax.set_xlim(-L, L)
    ax.set_ylim(-L, L)
    bare(ax)
    ax.plot([tick, tick], [-0.02 * L, 0.02 * L], color=INK, lw=1)
    ax.text(tick + 0.03 * L, -0.12 * L, str(tick), ha="center", color=INK)
axes[0].plot(c[0], c[1], color=INK, lw=1.6)
axes[1].plot(e[0], e[1], color=INK, lw=1.6)
arrow(axes[0], (0, 0), v1, RED)
arrow(axes[0], (0, 0), v2, BLUE)
axes[0].text(0.78, 0.8, r"$\vec v_1$", color=RED)
axes[0].text(0.78, -0.95, r"$\vec v_2$", color=BLUE)
w1, w2 = A @ v1, A @ v2
arrow(axes[1], (0, 0), w1, RED)
arrow(axes[1], (0, 0), w2, BLUE)
axes[1].text(w1[0] + 0.35, w1[1] + 0.1, r"$\sigma_1\vec u_1$", color=RED)
axes[1].text(w2[0] + 0.3, w2[1] - 0.9, r"$\sigma_2\vec u_2$", color=BLUE)
save(fig)
