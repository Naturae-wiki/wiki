"""Decay rates of nickel-56 and cobalt-56 per initial nickel nucleus, from the Bateman solution
with half-lives of 6 and 77 days, on a logarithmic scale. Used by
content/stellar-astronomy/evolved-stars/supernova-light-curves.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

l1, l2 = np.log(2) / 6.0, np.log(2) / 77.0
t = np.linspace(0, 400, 81)
r_ni = l1 * np.exp(-l1 * t)
r_co = l2 * l1 / (l1 - l2) * (np.exp(-l2 * t) - np.exp(-l1 * t))

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.semilogy(t, r_ni, color=RED, ls="--", lw=2)
ax.semilogy(t[1:], r_co[1:], color=BLUE, lw=2)
ax.set_ylim(1e-4, 0.2)
ax.set_xlim(0, 400)
ax.set_xticks([0, 100, 200, 300, 400])
ax.set_xlabel("days after explosion")
ax.set_ylabel("decays per day per initial Ni-56")
ax.text(68, 2.5e-4, "Ni-56 (dashed)\nhalf-life 6 d", color=RED, fontsize=12)
ax.text(150, 4.5e-3, "Co-56 (solid), slope set by 77 d half-life", color=BLUE, fontsize=12)
ax.axvline(24, color=INK, lw=0.8, ls=":")
ax.text(28, 0.1, "crossing at 24 d", fontsize=12)
save(fig)
