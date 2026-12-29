import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Invented loss table of the worked example (return period in years, loss in million euro)
T = np.array([10, 25, 50, 100, 500, 1000])
D = np.array([0, 20, 45, 80, 150, 170])
p = 1 / T
fig, ax = plt.subplots(figsize=(6.0, 3.9))
hi, lo = T <= 100, T >= 100
ax.fill_between(p[hi], D[hi], color=BLUE, alpha=0.18, lw=0)
ax.fill_between(np.append(p[lo], 0), np.append(D[lo], 170), color=RED, alpha=0.25, lw=0)
ax.plot(p, D, "o-", ms=5, color=INK)
ax.plot([0, 0.001], [170, 170], color=INK)
for t, q, d in zip(T, p, D):
    if t < 1000:
        ax.annotate(f"{t} yr", (q, d), xytext=(6, 5), textcoords="offset points", fontsize=9)
ax.text(0.0245, 7, "avoided by a\n100-year levee", color=BLUE, ha="center", fontsize=9)
ax.annotate("left behind\nthe levee", xy=(0.005, 60), xytext=(0.034, 105), color=RED, fontsize=9.5,
            arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.set_xlim(0, 0.108)
ax.set_ylim(0, 185)
ax.set_xlabel("annual probability of exceedance $p$")
ax.set_ylabel("loss $D$ (million euro)")
save(fig)
