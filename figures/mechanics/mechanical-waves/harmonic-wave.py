"""Harmonic wave in space and in time. Used by content/mechanics/mechanical-waves/harmonic-waves.md.

Run: python figures/mechanics/mechanical-waves/harmonic-wave.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 2.8))
x = np.linspace(0, 2.5, 400)
a1.plot(x, np.sin(2 * np.pi * x), color=BLUE)
a1.annotate("", xy=(1.25, 1.15), xytext=(0.25, 1.15), arrowprops=dict(arrowstyle="<->", color=INK))
a1.text(0.65, 1.25, r"$\lambda$")
a1.set(xlabel="$x$ (fixed $t$)", ylabel="$y$", xticks=[], yticks=[], ylim=(-1.2, 1.5))
a2.plot(x, np.sin(-2 * np.pi * x + 0.5), color=RED)
a2.annotate("", xy=(0.5 / (2 * np.pi) + 1.75, 1.15), xytext=(0.5 / (2 * np.pi) + 0.75, 1.15), arrowprops=dict(arrowstyle="<->", color=INK))
a2.text(1.29, 1.25, "$T$")
a2.set(xlabel="$t$ (fixed $x$)", xticks=[], yticks=[], ylim=(-1.2, 1.5))
fig.tight_layout()
save(fig)
