import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rng = np.random.default_rng(4)
yr = np.arange(40)
climate = 0.01 * yr + rng.normal(0, 0.6, 40)
A = 12 + climate + rng.normal(0, 0.21, 40) + 0.6 * (yr >= 20)
B = 9.5 + climate + rng.normal(0, 0.21, 40)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.4), constrained_layout=True)
a.plot(yr, A, "-o", ms=2.5, color=RED)
a.plot(yr, B, "-o", ms=2.5, color=BLUE)
a.text(1, 14.2, "station A", color=RED, fontsize=9)
a.text(1, 7.6, "station B", color=BLUE, fontsize=9)
a.set(xlabel="year", ylabel="annual mean (°C)", ylim=(7, 15))
a.set_title("(a)", loc="left", fontsize=10)
d = A - B
b.plot(yr, d, "o", ms=3.5, color=INK)
for s, e in ((0, 20), (20, 40)):
    b.plot([s, e - 1], [d[s:e].mean()] * 2, color=GREEN, lw=2)
b.axvline(19.5, color=OCHRE, ls="--", lw=1)
b.set(xlabel="year", ylabel="A minus B (K)", ylim=(1.5, 4.1))
b.text(20.2, 1.65, "station A moved", color=OCHRE, fontsize=9)
b.set_title("(b)", loc="left", fontsize=10)
print("step", d[20:].mean() - d[:20].mean())
save(fig)
