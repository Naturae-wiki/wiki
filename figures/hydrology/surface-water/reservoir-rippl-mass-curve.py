import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Monthly inflow of the worked example (million m3), April to March, repeated for two years
I = np.array([60, 90, 80, 40, 20, 10, 10, 20, 30, 30, 30, 60] * 2, float)
M = np.concatenate([[0], np.cumsum(I)])
d = 35.0
t = np.arange(25)

fig, ax = plt.subplots(figsize=(6.2, 4.2))
ax.plot(t, M, color=BLUE, marker="o", ms=3, label="cumulative inflow")
tt = np.array([4, 16])
ax.plot(tt, M[4] + d * (tt - 4), color=RED, ls="--", label="demand, 35 per month")
ax.plot([11, 11], [M[11], M[4] + d * 7], color=INK, lw=2)
ax.text(10.6, 520, "$K = 95$", ha="right", va="bottom")
ax.annotate("full", (4, M[4]), xytext=(2.2, M[4] + 45), arrowprops=dict(arrowstyle="-", lw=1, color=INK))
ax.annotate("emptiest", (11, M[11]), xytext=(9.6, M[11] - 120), arrowprops=dict(arrowstyle="-", lw=1, color=INK))
ax.set_xlim(0, 24)
ax.set_ylim(0, 1000)
ax.set_xticks([0, 4, 8, 12, 16, 20, 24])
ax.set_xlabel("time since 1 April of the first year (months)")
ax.set_ylabel("cumulative volume (million m³)")
ax.legend(loc="lower right", frameon=False)
save(fig)
if __name__ == "__main__":
    for q in (30, 35, 37.5, 40):
        K = k = 0
        path = []
        for v in I:
            k = max(0, k + q - v); path.append(k); K = max(K, k)
        print(q, K, path[:13])
    print(I[:12].sum(), M)
    print(35e6 / (365.25 / 12 * 86400), 1e6 * .95 / 1200 * 1000 / 1e6, 60 / (0.95 / 1.2))
