import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R = np.linspace(1, 3, 5)
T = np.linspace(0, np.pi / 2, 7)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.8))
for r in R:
    a.plot([r, r], [T[0], T[-1]], color=BLUE, lw=1)
    s = np.linspace(T[0], T[-1], 40)
    b.plot(r * np.cos(s), r * np.sin(s), color=BLUE, lw=1)
for t in T:
    a.plot([R[0], R[-1]], [t, t], color=INK, lw=0.8)
    b.plot([R[0] * np.cos(t), R[-1] * np.cos(t)], [R[0] * np.sin(t), R[-1] * np.sin(t)], color=INK, lw=0.8)
for i, col in ((0, OCHRE), (3, RED)):
    r0, r1, t0, t1 = R[i], R[i + 1], T[2], T[3]
    a.fill([r0, r1, r1, r0], [t0, t0, t1, t1], color=col, alpha=0.6, lw=0)
    s = np.linspace(t0, t1, 12)
    b.fill(np.r_[r0 * np.cos(s), r1 * np.cos(s[::-1])], np.r_[r0 * np.sin(s), r1 * np.sin(s[::-1])],
           color=col, alpha=0.6, lw=0)
a.set_xlim(0, 3.3)
a.set_ylim(0, 1.75)
a.set_xticks([0, 1, 2, 3])
a.set_yticks([0, np.pi / 4, np.pi / 2], ["0", r"$\pi/4$", r"$\pi/2$"])
a.set_xlabel("$r$")
a.set_ylabel(r"$\theta$")
b.set_xlim(0, 3.3)
b.set_ylim(0, 3.3)
b.set_aspect("equal")
b.set_xticks([0, 1, 2, 3])
b.set_yticks([0, 1, 2, 3])
b.set_xlabel("$x$")
b.set_ylabel("$y$")
fig.tight_layout()
save(fig)
