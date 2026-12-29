import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

q = np.arange(1, 121)
d = np.abs(q*np.pi - np.rint(q*np.pi))
rec = [i for i in range(len(q)) if i == 0 or d[i] < d[:i].min()]
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.semilogy(q, d, "o", color=BLUE, ms=3)
ax.semilogy(q[rec], d[rec], "o", color=RED, ms=6)
for i, s, dx, dy, ha in zip(rec, ["3/1", "22/7", "333/106", "355/113"], [2, 2, -2, -2], [.6, .75, .75, 1], ["left", "left", "right", "right"]):
    ax.text(q[i] + dx, d[i]*dy, f"${s}$", color=RED, ha=ha, va="center")
ax.set_xlim(-2, 124); ax.set_ylim(1e-5, 1)
ax.set_xlabel(r"$q$"); ax.set_ylabel(r"$|q\pi-p|$, $p$ nearest integer")
save(fig)
