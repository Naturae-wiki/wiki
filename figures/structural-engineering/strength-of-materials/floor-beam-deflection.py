"""Moment, slope and deflection of the floor beam of the example."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

w, L, EI = 18e3, 6.0, 210e9 * 81.471e-6
x = np.linspace(0, L, 41)
M = w * x * (L - x) / 2 / 1e3
th = w / (24 * EI) * (L**3 - 6 * L * x**2 + 4 * x**3) * 1e3
v = w / (24 * EI) * (L**3 * x - 2 * L * x**3 + x**4) * 1e3
fig, ax = plt.subplots(3, 1, figsize=(6.4, 5.4), sharex=True)
for a, f, l, c in zip(ax, (M, th, v), ("$M$ (kN m)", "$v'$ (mrad)", "$v$ (mm)"), (RED, INK, BLUE)):
    a.fill_between(x, f, color=c, alpha=.12, lw=0); a.plot(x, f, color=c, lw=2)
    a.axhline(0, color=INK, lw=.9); a.axvline(3, color=INK, lw=.8, ls=":"); a.set_ylabel(l)
    a.spines[["right", "top"]].set_visible(False)
ax[0].set_ylim(0, 105); ax[0].text(3.08, 87, "81.0")
ax[1].set_ylim(-13, 13); ax[1].text(.9, 9.2, "+9.47"); ax[1].text(4.95, -11, "−9.47", ha="right"); ax[1].text(3.08, 1.2, "0")
ax[2].set_ylim(23, 0); ax[2].text(3.08, 21.6, "17.8"); ax[2].set_xlabel("$x$ (m)"); ax[2].set_xlim(0, 6)
fig.align_ylabels(); fig.tight_layout(); save(fig)
