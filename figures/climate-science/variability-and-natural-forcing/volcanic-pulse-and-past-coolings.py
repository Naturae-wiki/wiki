import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

C, lam, year = 1025 * 3990 * 70 * 0.71, 1.9, 3.156e7
ta, ts = 1.0, C / lam / year
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.6), constrained_layout=True)
t = np.linspace(0, 10, 150)
T = -4 * year / C * (np.exp(-t / ts) - np.exp(-t / ta)) / (1 / ta - 1 / ts)
a.plot(t, -np.exp(-t / ta), color=OCHRE, label="forcing / peak")
a.plot(t, T, color=BLUE, label="temperature (K)")
i = T.argmin()
a.plot(t[i], T[i], "o", color=BLUE, ms=4)
a.axhline(0, color=INK, lw=0.6)
a.set(xlabel="years after the eruption", ylabel="change", ylim=(-1.05, 0.1))
a.legend(loc="lower right", frameon=False, fontsize=8)
a.set_title("(a)", loc="left", fontsize=10)
names = ["536–546", "1258–60 (Samalas)", "1453–60", "1809–20 (Tambora)", "1883–86 (Krakatoa)", "1991–93 (Pinatubo)"]
val = [1.4, 1.3, 1.2, 1.7, 0.3, 0.5]
y = np.arange(6)[::-1]
b.barh(y, val, color=BLUE, height=0.6)
for yy, v in zip(y, val):
    b.text(v + 0.04, yy, f"{v}", va="center", fontsize=8)
b.set_yticks(y, names, fontsize=8)
b.set(xlabel="peak cooling, N. Hemisphere (K)", xlim=(0, 2))
b.set_title("(b)", loc="left", fontsize=10)
save(fig)
