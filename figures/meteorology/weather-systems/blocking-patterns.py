"""Idealised 500 hPa height fields: westerly flow, omega block, Rex block (invented fields, northern hemisphere)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x, y = np.meshgrid(np.linspace(-40, 40, 21), np.linspace(30, 75, 21))   # degrees
base = 5520 - 210 * np.tanh((y - 50) / 14) - 2.5 * (y - 50)


def bump(x0, y0, sx, sy):
    return np.exp(-((x - x0) / sx)**2 - ((y - y0) / sy)**2)


fields = [base + 35 * np.sin(2 * np.pi * x / 50) * np.exp(-((y - 50) / 14)**2),
          base + 330 * bump(0, 59, 14, 11) - 190 * bump(-23, 44, 9, 8) - 190 * bump(23, 44, 9, 8),
          base + 350 * bump(0, 62, 15, 7.5) - 260 * bump(0, 45, 14, 7)]
titles = ["Westerly flow", "Omega block", "Rex block"]
labels = [[], [(0, 59, "H"), (-23.5, 43.5, "L"), (23.5, 43.5, "L")], [(0, 62.5, "H"), (0, 45, "L")]]
fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.5), sharey=True)
for ax, F, t, lab in zip(axs, fields, titles, labels):
    ax.contour(x, y, F, levels=[5320, 5480, 5640], colors=[INK], linewidths=1.1, linestyles="-")
    ax.contour(x, y, F, levels=[5400, 5560], colors=[BLUE], linewidths=2.6, linestyles="-")
    ax.set_title(t, fontsize=11)
    ax.set(xticks=[-30, 0, 30], yticks=[30, 50, 70])
    for u, v, s in lab:
        ax.text(u, v, s, ha="center", va="center", fontsize=14, fontweight="bold", color=RED if s == "H" else BLUE)
axs[1].set_xlabel("longitude (°)")
axs[0].set_ylabel("latitude (°N)")
fig.tight_layout()
save(fig)
