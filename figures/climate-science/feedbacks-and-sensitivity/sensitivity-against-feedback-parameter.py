import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

F2 = 3.71  # W/m^2
lam = np.linspace(0.6, 3.8, 120)
fig, ax = plt.subplots(figsize=(5.6, 3.9))
ax.fill_between([0.6, F2 / 2.5], 2.5, 4, color=OCHRE, alpha=0.25, lw=0)
ax.fill_between([F2 / 4, F2 / 2.5], 0, 4, color=BLUE, alpha=0.2, lw=0)
ax.plot(lam, F2 / lam, color=RED, lw=2)
ax.plot([F2 / 3], [3], "o", color=INK)
ax.text(1.62, 3.2, "likely range (2021)\nbest estimate 3 K", color=INK, fontsize=9)
ax.plot([3.71 / 1.0], [1.0], "s", color=INK, ms=5)
ax.text(3.7, 1.25, "no feedbacks", ha="right", fontsize=9)
ax.set_xlim(0.6, 3.8)
ax.set_ylim(0, 6.3)
ax.set_xlabel(r"feedback parameter $\lambda$ (W m$^{-2}$ K$^{-1}$)")
ax.set_ylabel("sensitivity $S$ (K)")
save(fig)
