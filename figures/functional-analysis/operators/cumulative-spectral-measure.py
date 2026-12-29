import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

N = 21
lam, V = np.linalg.eigh(np.eye(N, k=1) + np.eye(N, k=-1))
w = V[N // 2] ** 2
keep = w > 1e-9
steps = np.concatenate([[-2.3], lam[keep], [2.3]])
cum = np.concatenate([[0], np.cumsum(w[keep]), [1]])
x = 2 * np.cos(np.linspace(np.pi, 0, 120))
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.step(steps, cum, where="post", color=BLUE, label="21 sites")
ax.plot(x, 1 - np.arccos(np.clip(x / 2, -1, 1)) / np.pi, color=RED, label="infinite line")
ax.set_xlabel(r"$\lambda$")
ax.set_ylabel(r"measure of $(-\infty,\lambda]$")
ax.legend(loc="upper left")
save(fig)
