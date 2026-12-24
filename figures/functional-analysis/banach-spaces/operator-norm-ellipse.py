import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[1, 2], [0, 2]])
t = np.linspace(0, 2 * np.pi, 121)
c = np.array([np.cos(t), np.sin(t)])
e = A @ c
u, s, v = np.linalg.svd(A)
w = s[0] * u[:, 0] * np.sign(u[0, 0])
fig, ax = plt.subplots(figsize=(4.8, 4.4))
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
ax.plot(*c, "--", color=BLUE)
ax.plot(*e, color=RED)
arrow(ax, (0, 0), w)
ax.text(w[0] + 0.1, w[1] + 0.08, r"$\|A\|\approx2.92$")
ax.set_xlim(-2.6, 3.6)
ax.set_ylim(-2.4, 2.6)
bare(ax)
save(fig)
