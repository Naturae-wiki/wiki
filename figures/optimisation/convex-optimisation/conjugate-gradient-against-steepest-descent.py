import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A, x0 = np.diag([1.0, 10.0]), np.array([10.0, 1.0])
sd = [x0]
for _ in range(14):
    r = -A @ sd[-1]
    sd.append(sd[-1] + (r @ r) / (r @ A @ r) * r)
cg, r = [x0], -A @ x0
p = r
for _ in range(2):
    a = (r @ r) / (p @ A @ p)
    cg.append(cg[-1] + a * p)
    new = r - a * A @ p
    p = new + (new @ new) / (r @ r) * p
    r = new
sd, cg = np.array(sd), np.array(cg)
assert np.allclose(cg[2], 0)
fig, ax = plt.subplots(figsize=(6.6, 3.8))
th = np.linspace(0, 2 * np.pi, 120)
for q in sd[:6]:
    c = np.sqrt(q @ A @ q)
    ax.plot(c * np.cos(th), c / np.sqrt(10) * np.sin(th), color=INK, lw=0.7, alpha=0.45)
ax.plot(*sd.T, color=BLUE, marker="o", ms=3.5, lw=1.4, label="steepest descent")
ax.plot(*cg.T, color=RED, marker="s", ms=5, lw=2.2, label="conjugate gradient")
ax.set_xlim(-2.5, 12.5)
ax.set_ylim(-2, 2.4)
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
save(fig)
