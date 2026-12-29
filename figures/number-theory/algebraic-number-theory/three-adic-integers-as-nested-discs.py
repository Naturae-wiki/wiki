import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.6, 5.2))
t = np.linspace(0, 2 * np.pi, 90)
ang = [np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3]
circ = lambda c, r, **k: ax.plot(c.real + r * np.cos(t), c.imag + r * np.sin(t), **k)
circ(0j, 1.0, color=INK, lw=1.4)
ax.text(0.86, 0.8, r"$\mathbb{Z}_3$", fontsize=15)
for a, col in zip(range(3), (RED, BLUE, GREEN)):
    A = 0.54 * np.exp(1j * ang[a])
    circ(A, 0.43, color=col, lw=1.8)
    out = A / abs(A)
    p = (1.12 if a == 0 else 1.3) * out
    ax.text(p.real, p.imag, rf"${a}$ mod $3$", color=col, ha="center", va="center")
    for b in range(3):
        n = a + 3 * b
        B = A + 0.225 * np.exp(1j * ang[b])
        circ(B, 0.18, color=col, lw=1.0)
        ax.text(B.real, B.imag + 0.055, str(n), ha="center", va="center", fontsize=12)
        ax.text(B.real, B.imag - 0.065, f"{n + 9}, {n + 18}", ha="center", va="center", fontsize=8)
bare(ax)
save(fig)
