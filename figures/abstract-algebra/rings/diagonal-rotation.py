import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# orthonormal basis of the plane seen from the tip of (1,1,1)
u = np.ones(3) / np.sqrt(3)
e2 = np.array([0, 0, 1]) - u[2] * u
e2 /= np.linalg.norm(e2)
e1 = np.cross(e2, u)
fig, ax = plt.subplots(figsize=(4.4, 4))
P = [np.array([v @ e1, v @ e2]) for v in np.eye(3)]
for p, name, c in zip(P, "ijk", (RED, BLUE, GREEN)):
    arrow(ax, (0, 0), p, color=c)
    ax.text(*(p * 1.16), f"${name}$", color=c, fontsize=16, ha="center", va="center")
for p in P:
    a = np.arctan2(p[1], p[0])
    t = np.linspace(a + .2, a + 2 * np.pi / 3 - .2, 30)
    ax.plot(.5 * np.cos(t), .5 * np.sin(t), color=INK, lw=1.3)
    end = .5 * np.array([np.cos(t[-1]), np.sin(t[-1])])
    d = np.array([-np.sin(t[-1]), np.cos(t[-1])]) * .06
    arrow(ax, end, d, lw=1.3)
    m = a + np.pi / 3
    ax.text(.7 * np.cos(m), .7 * np.sin(m), "120°", ha="center", va="center", fontsize=11)
ax.plot(0, 0, "o", color=INK, ms=6)
ax.set(xlim=(-1, 1), ylim=(-.7, 1.05))
bare(ax)
save(fig)
