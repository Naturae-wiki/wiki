"""Rule of Vs: outcrop of a plane crossing a valley, computed for five orientations of the plane."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g, s = 0.20, 0.50        # gradient of the valley floor, slope of the sides
x = np.array([-400, 0, 400.0])
cases = [("horizontal", 0, "on contour"),
         ("dips upstream 30°", 30, "blunt V, upstream"),
         ("vertical", 90, "straight"),
         ("dips downstream 30°", -30, "V downstream"),
         ("dips downstream 5°", -5, "sharp V, upstream")]
fig, axs = plt.subplots(1, 5, figsize=(10.2, 4.4), sharey=True)
for ax, (name, d, txt) in zip(axs, cases):
    for h in range(-200, 201, 100):                       # z = -g y + s|x|
        ax.plot(x, (s * np.abs(x) - h) / g, color=OCHRE, lw=0.7)
    ax.plot([0, 0], [-500, 490], color=BLUE, lw=1.6, ls=(0, (5, 2)))
    ax.annotate("", xy=(0, 490), xytext=(0, 380), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6))
    m = 0 if d == 90 else s / (g + np.tan(np.radians(d)))
    ax.plot(x, m * np.abs(x), color=RED, lw=3)
    ax.set_xlim(-250, 250); ax.set_ylim(500, -500)       # downstream is towards the bottom
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(True)
    ax.set_title(name, fontsize=10)
    ax.set_xlabel(txt, fontsize=9)
axs[0].plot([-230, -30], [-420, -420], color=INK, lw=2)
axs[0].text(-130, -440, "200 m", ha="center", va="bottom", fontsize=9, bbox=dict(fc="white", ec="none", pad=0.8))
fig.tight_layout()
save(fig)
