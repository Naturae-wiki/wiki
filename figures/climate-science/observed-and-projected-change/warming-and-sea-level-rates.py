import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.5), constrained_layout=True)
v = np.array([1.59, 1.09, 0.88])
lo, hi = np.array([1.34, 0.95, 0.68]), np.array([1.83, 1.20, 1.01])
a.bar(range(3), v, color=[OCHRE, RED, BLUE], width=0.6)
a.errorbar(range(3), v, yerr=[v - lo, hi - v], fmt="none", color=INK, capsize=4, lw=1.2)
for x, y, h in zip(range(3), v, hi):
    a.text(x, h + 0.04, f"{y:.2f}", ha="center", fontsize=9)
a.set_xticks(range(3), ["land", "globe", "sea surface"])
a.set(ylabel="warming (°C)", ylim=(0, 2.1))
a.set_title("(a)", loc="left", fontsize=10)
r = [200 / 117, 2.3, 4.62]
b.bar(range(3), r, color=BLUE, width=0.6)
b.errorbar([0], [r[0]], yerr=[[r[0] - 150 / 117], [250 / 117 - r[0]]], color=INK, capsize=4, lw=1.2)
for x, y, h in zip(range(3), r, [250 / 117, 2.3, 4.62]):
    b.text(x, h + 0.1, f"{y:.1f}", ha="center", fontsize=9)
b.set_xticks(range(3), ["1901–2018", "since the 1970s", "2013–2022"])
b.set(ylabel="sea level rise (mm per year)", ylim=(0, 5.4))
b.set_title("(b)", loc="left", fontsize=10)
save(fig)
