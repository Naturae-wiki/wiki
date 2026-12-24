"""Sixth roots of unity and cube roots of 8i."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(8.4, 4))
s = np.linspace(0, 2 * np.pi, 120)


def draw(ax, w, n, col, labels):
    R, al = abs(w) ** (1 / n), np.angle(w)
    z = R * np.exp(1j * (al + 2 * np.pi * np.arange(n)) / n)
    bare(ax)
    ax.plot(R * np.cos(s), R * np.sin(s), color=INK, lw=1)
    L = 1.3 * R
    ax.plot([-L, L], [0, 0], color=INK, lw=0.7)
    ax.plot([0, 0], [-L, L], color=INK, lw=0.7)
    c = np.append(z, z[0])
    ax.plot(c.real, c.imag, color=col, lw=1.4, ls="--")
    for p, t in zip(z, labels):
        arrow(ax, (0, 0), (p.real, p.imag), color=col, lw=1.6)
        ax.plot([p.real], [p.imag], "o", color=col, ms=6)
        q = p * 1.2
        if n == 3:
            q = p + 0.62 * np.sign(p.real) + 0.42j if p.imag > 0 else p + 0.42 - 0.28j
        if abs(p.real) < 1e-9 or abs(p.imag) < 1e-9:
            q = q + 0.12 * R * (1j if abs(p.imag) < 1e-9 else 1.6)
        ax.text(q.real, q.imag, t, color=col, ha="center", va="center")
    ax.set_xlim(-1.75 * R, 1.75 * R)
    ax.set_ylim(-1.35 * R, 1.35 * R)


draw(axs[0], 1, 6, BLUE, ["1", r"$\omega$", r"$\omega^2$", r"$-1$", r"$\omega^4$", r"$\omega^5$"])
draw(axs[1], 8j, 3, RED, [r"$\sqrt{3}+i$", r"$-\sqrt{3}+i$", r"$-2i$"])
th = np.linspace(0, np.pi / 6, 20)
axs[1].plot(0.8 * np.cos(th), 0.8 * np.sin(th), color=OCHRE)
axs[1].text(0.55, -0.27, r"$\pi/6$", color=OCHRE, ha="center", va="center")
save(fig)
