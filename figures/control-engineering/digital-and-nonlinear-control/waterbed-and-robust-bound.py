"""Waterbed effect on a linear frequency axis, and robust stability bound for a neglected delay."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

def loop(w, k):
    return k / (1j * w * (1 + 0.5j * w) * (1 + 0.1j * w))


fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 3.7))
w = np.r_[np.linspace(0.02, 5, 45), np.linspace(5.2, 12, 12)]
s4 = np.log(abs(1 / (1 + loop(w, 4))))
s2 = np.log(abs(1 / (1 + loop(w, 2))))
p.fill_between(w, s4, 0, where=s4 < 0, color=BLUE, alpha=0.18, lw=0, interpolate=True)
p.fill_between(w, s4, 0, where=s4 > 0, color=RED, alpha=0.18, lw=0, interpolate=True)
p.axhline(0, color=INK, lw=0.8)
p.plot(w, s4, color=INK)
p.plot(w, s2, color=BLUE, ls="--")
p.text(1.35, -2.0, "reduced", fontsize=9)
p.text(4.6, 0.55, "amplified", fontsize=9)
p.text(5.2, -0.45, "solid: gain 4\ndashed: gain 2", fontsize=9, va="top")
p.set(xlim=(0, 12), ylim=(-3, 1.4), xticks=[0, 4, 8, 12], yticks=[-3, -2, -1, 0, 1], xlabel="$\\omega$ (rad/s)", ylabel="$\\ln|S|$")

w = np.geomspace(0.3, 15, 45)
T = loop(w, 4) / (1 + loop(w, 4))
q.loglog(w, abs(T), color=INK)
q.loglog(w, 1 / abs(np.exp(-1j * w * 0.164) - 1), color=RED, ls="--")
q.loglog(w, 1 / abs(np.exp(-1j * w * 0.08) - 1), color=BLUE, ls=":")
q.text(0.33, 0.62, "$|T|$", fontsize=11)
q.text(0.33, 3.0, "bound, 0.164 s", color=RED, fontsize=9)
q.text(2.1, 9, "bound, 0.08 s", color=BLUE, fontsize=9)
q.set(xlim=(0.3, 15), ylim=(0.05, 40), xlabel="$\\omega$ (rad/s)", ylabel="magnitude")
q.minorticks_off()
q.set_xticks([1, 10], ["1", "10"])
q.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
fig.tight_layout()
save(fig)
