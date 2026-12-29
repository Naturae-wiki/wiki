import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

names = ["1-1.9", "1-2.6", "2-4.5", "3-7.0", "5-8.5"]
mid = np.array([1.6, 1.7, 2.0, 2.1, 2.4])
end = np.array([1.4, 1.8, 2.7, 3.6, 4.4])
lo = np.array([1.0, 1.3, 2.1, 2.8, 3.3])
hi = np.array([1.8, 2.4, 3.5, 4.6, 5.7])
sm_end = (hi - lo) / 3.29
r = np.mean(sm_end / end)
shares = []
for m, vm in ((mid, np.mean((r * mid) ** 2)), (end, np.mean(sm_end**2))):
    v = np.array([m.var(), vm, 0.12**2])
    shares.append(100 * v / v.sum())
    print(np.sqrt(v), shares[-1])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.8), width_ratios=[1.3, 1])
for i, c in enumerate([GREEN, BLUE, INK, OCHRE, RED]):
    a.plot(i - 0.15, mid[i], "o", color=c, mfc="white")
    a.errorbar(i + 0.15, end[i], yerr=[[end[i] - lo[i]], [hi[i] - end[i]]], fmt="o", color=c, capsize=3)
a.set_xticks(range(5), names)
a.set_xlabel("scenario (SSP)")
a.set_ylabel("warming above 1850-1900 (K)")
a.set_ylim(0, 6)
a.set_title("(a)", loc="left")
bottom = np.zeros(2)
S = np.array(shares)
for j, (n, c) in enumerate([("scenario", RED), ("model", BLUE), ("internal", OCHRE)]):
    b.bar([0, 1], S[:, j], bottom=bottom, color=c, width=0.5, label=n)
    bottom += S[:, j]
b.set_xticks([0, 1], ["2041-2060", "2081-2100"])
b.set_xlim(-0.5, 2.5)
b.set_ylabel("share of variance (%)")
b.legend(loc="center right")
b.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
