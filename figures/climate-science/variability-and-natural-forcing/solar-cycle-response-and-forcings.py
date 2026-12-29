import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

C, lam, year = 1025 * 3990 * 70 * 0.71, 1.9, 3.156e7
w = 2 * np.pi / (11 * year)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.5), constrained_layout=True)
t = np.linspace(0, 33, 150)
z = 1 / (lam + 1j * w * C)
F0 = 0.12
a.plot(t, F0 * np.sin(w * t * year), color=OCHRE, label="forcing (W/m²)")
a.plot(t, F0 * abs(z) * np.sin(w * t * year + np.angle(z)), color=RED, label="temperature (K)")
a.axhline(0, color=INK, lw=0.6)
a.set(xlabel="time (years)", ylabel="departure from mean", ylim=(-0.15, 0.22))
a.legend(loc="upper center", ncol=2, frameon=False, fontsize=8)
a.set_title("(a)", loc="left", fontsize=10)
v = [0.24, 0.12, 2.72]
b.bar([0, 1, 2], v, color=[OCHRE, OCHRE, BLUE], width=0.6)
b.errorbar([2], [2.72], yerr=[[0.76], [0.76]], color=INK, capsize=4, lw=1.2)
for x, y in ((0, 0.24), (1, 0.12)):
    b.text(x, y + 0.08, f"{y:.2f}", ha="center", fontsize=9)
b.text(2.08, 2.9, "2.72", fontsize=9)
b.set_xticks([0, 1, 2], ["solar cycle\n(min to max)", "Sun 1750–2007\n(at most)", "human\n1750–2019"], fontsize=8)
b.set(ylabel="forcing (W/m²)", ylim=(0, 3.8))
b.set_title("(b)", loc="left", fontsize=10)
save(fig)
