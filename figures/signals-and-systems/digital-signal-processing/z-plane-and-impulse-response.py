"""Poles and region of convergence of H(z) = 1/(1 - 1.2/z + 0.72/z^2), and its impulse response."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

r = np.sqrt(0.72)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.1), gridspec_kw=dict(width_ratios=[1, 1.25]))
L = 1.6
a.set_facecolor("none")
a.add_patch(plt.Rectangle((-L, -L), 2 * L, 2 * L, color=BLUE, alpha=0.15, lw=0))
a.add_patch(plt.Circle((0, 0), r, fc="white", ec=BLUE, ls="--", lw=1.4))
a.add_patch(plt.Circle((0, 0), 1, fc="none", ec=INK, lw=1.8))
a.axhline(0, color=INK, lw=0.6)
a.axvline(0, color=INK, lw=0.6)
a.plot([0.6, 0.6], [0.6, -0.6], "x", color=RED, ms=10, mew=2.5)
for s in (6, 11):
    a.plot(0, 0, "o", mfc="none", mec=INK, ms=s, mew=1.3)
a.text(0.5, 0.42, "$p$", color=RED, ha="right", va="center")
a.text(0.5, -0.42, "$p^*$", color=RED, ha="right", va="center")
a.text(-1.5, 1.35, "ROC: $|z|>0.849$", color=BLUE)
a.text(0.05, -1.25, "$|z|=1$", color=INK)
a.set(xlim=(-L, L), ylim=(-L, L), xlabel="Re $z$", ylabel="Im $z$", xticks=[-1, 0, 1], yticks=[-1, 0, 1])
a.set_aspect("equal")
a.grid(False)

h = [1, 1.2]
for n in range(2, 25):
    h.append(1.2 * h[-1] - 0.72 * h[-2])
n = np.arange(25)
b.vlines(n, 0, h, color=INK, lw=1.4)
b.plot(n, h, "o", color=INK, ms=4.5)
t = np.linspace(0, 24, 60)
for s in (1, -1):
    b.plot(t, s * np.sqrt(2) * r**t, "--", color=BLUE, lw=1.3)
b.text(5.2, 0.85, r"$\sqrt{2}\;0.849^{\,n}$", color=BLUE)
b.axhline(0, color=INK, lw=0.6)
b.set(xlabel="sample $n$", ylabel="$h[n]$", xticks=range(0, 25, 4), ylim=(-1.6, 1.6))
fig.tight_layout()
save(fig)
