import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.9))
t = np.linspace(0, 2 * np.pi, 120)
for ax, n, c, lab in ((axs[0], 3, 2.0, [r"$\sqrt[3]{2}$", r"$\omega\sqrt[3]{2}$", r"$\omega^2\sqrt[3]{2}$"]),
                      (axs[1], 4, -1.0, [r"$\zeta$", r"$\zeta^3$", r"$\zeta^5$", r"$\zeta^7$"])):
    a0 = 0 if c > 0 else np.pi / n
    R = abs(c) ** (1 / n)
    z = R * np.exp(1j * (a0 + 2 * np.pi * np.arange(n) / n))
    assert np.allclose(z ** n, c)
    ax.plot(R * np.cos(t), R * np.sin(t), color=INK, lw=0.9, ls="--")
    ax.plot([-1.75, 1.75], [0, 0], color=INK, lw=0.8)
    ax.plot([0, 0], [-1.6, 1.6], color=INK, lw=0.8)
    zz = np.append(z, z[0])
    ax.plot(zz.real, zz.imag, color=BLUE, lw=1.4)
    for i, (w, s) in enumerate(zip(z, lab)):
        ax.plot(w.real, w.imag, "o", color=RED if i == 0 else BLUE, ms=8)
        p = w * (R + 0.32) / R + (0.12 + 0.2j if n == 3 and i == 0 else 0)
        ax.text(p.real, p.imag, s, ha="center", va="center", fontsize=13)
    ax.set_xlim(-1.8, 1.95)
    ax.set_ylim(-1.9, 1.65)
    ax.text(0, -1.85, r"$x^3-2$: degree 6" if n == 3 else r"$x^4+1$: degree 4", ha="center", fontsize=12)
    bare(ax)
save(fig)
