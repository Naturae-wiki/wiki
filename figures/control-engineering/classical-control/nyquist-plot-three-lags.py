"""Nyquist plots of K/(s+1)^3 for K = 4 and 12, and of 2/(s-1)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, z, b) = plt.subplots(1, 3, figsize=(11.5, 4.4))
w = np.tan(np.linspace(0, np.pi / 2 - 1e-6, 48))

def draw(ax, f, color, ls, marks, label):
    L = f(1j * w)
    ax.plot(L.real, L.imag, color=color, ls=ls, lw=2, label=label)
    ax.plot(L.real, -L.imag, color=color, ls=ls, lw=1)
    for x in marks:
        for s in (1, -1):
            p, q = f(1j * s * x), f(1j * s * x + 0.02j)
            ax.annotate("", xy=(q.real, q.imag), xytext=(p.real, p.imag),
                        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5, mutation_scale=16))

draw(a, lambda s: 12 / (s + 1) ** 3, RED, "-", [0.45], "$K=12$: unstable")
draw(a, lambda s: 4 / (s + 1) ** 3, BLUE, "--", [0.45], "$K=4$: stable")
draw(b, lambda s: 2 / (s - 1), INK, "-", [1.0], None)
draw(z, lambda s: 12 / (s + 1) ** 3, RED, "-", [1.5], None)
draw(z, lambda s: 4 / (s + 1) ** 3, BLUE, "--", [1.4], None)
for ax in (a, z, b):
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.6)
    ax.plot(-1, 0, "x", color=INK, ms=9, mew=2.5)
    ax.set_aspect("equal")
    ax.set_xlabel(r"Re $L(\mathrm{j}\omega)$")

z.annotate("$-1$", (-1, 0.04), (-1.2, 0.5), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.text(-1, 0.13, "$-1$", ha="center")
a.set(xlim=(-4.5, 13), ylim=(-9.5, 13.5), title="$K/(s+1)^3$")
z.set(xlim=(-2.2, 0.6), ylim=(-1.5, 1.5), title="$K/(s+1)^3$, near $-1$")
b.set(xlim=(-2.3, 0.5), ylim=(-1.5, 1.5), title="$2/(s-1)$")
a.set_ylabel(r"Im $L(\mathrm{j}\omega)$")
a.set_yticks([-5, 0, 5, 10])
z.set_yticks([-1, 0, 1])
b.set_yticks([-1, 0, 1])
z.set_xticks([-2, -1, 0])
b.set_xticks([-2, -1, 0])
a.legend(loc="upper right", frameon=False)
fig.tight_layout()
save(fig)
