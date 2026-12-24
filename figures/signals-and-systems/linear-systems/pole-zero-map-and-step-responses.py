"""Pole-zero map of H(s) = 2(s+5)/(s^2+2s+10) and step responses with the same poles and different zeros."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1, 1.15]))
a.axvspan(0, 2, color=INK, alpha=0.07, lw=0)
a.axhline(0, color=INK, lw=0.8)
a.axvline(0, color=INK, lw=0.8)
for p, c in ((-1 + 3j, RED), (-1 - 3j, RED), (-5 + 0j, BLUE)):
    a.plot([p.real, 0], [p.imag, 3], color=c, lw=1.3, ls="-" if c == RED else "--")
a.plot([-1, -1], [3, -3], "x", color=RED, ms=11, mew=2.5)
a.plot([-5], [0], "o", color=BLUE, ms=10, mew=2.2, mfc="white")
a.plot([0], [3], "s", color=INK, ms=5)
a.text(0.25, 2.8, r"$\mathrm{j}3$")
a.text(-0.4, 3.45, "1.00", color=RED, ha="center", fontsize=10)
a.text(-0.9, -1.2, "6.08", color=RED, ha="right", fontsize=10)
a.text(-3.0, 1.75, "5.83", color=BLUE, ha="center", fontsize=10)
a.text(-1.25, 3.3, "pole", color=RED, ha="right")
a.text(-1.25, -3.4, "pole", color=RED, ha="right")
a.text(-5, -0.75, "zero", color=BLUE, ha="center")
a.text(1, -4.1, "unstable\nside", ha="center", va="center", fontsize=9)
a.set(xlim=(-6, 2), ylim=(-4.7, 4.7), xlabel=r"$\sigma$ (s$^{-1}$)", ylabel=r"$\omega$ (rad/s)")
a.set_aspect("equal")

t = np.linspace(0, 5, 90)
e, c, s = np.exp(-t), np.cos(3 * t), np.sin(3 * t)
b.axhline(1, color=INK, lw=0.7)
b.axhline(0, color=INK, lw=0.7)
b.plot(t, 1 - e * (c - s / 3), color=BLUE, ls="--", lw=1.8, label="zero at $-5$")
b.plot(t, 1 - e * (c + s / 3), color=INK, lw=2, label="no zero")
b.plot(t, 1 - e * (c + s), color=OCHRE, ls="-.", lw=1.8, label="zero at $+5$")
b.set(xlabel="time (s)", ylabel="step response", xlim=(0, 5), ylim=(-0.4, 1.65))
b.legend(loc="center right", bbox_to_anchor=(1, 0.38), frameon=False)
fig.tight_layout()
save(fig)
