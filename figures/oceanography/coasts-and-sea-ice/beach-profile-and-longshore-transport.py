import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7), layout="constrained")
x = np.linspace(0, 200, 120)
base = 3.0 - 0.034 * x
summer = np.minimum(base + 1.6 * np.exp(-((x - 45) / 28) ** 2), 2.9)
winter = base - 0.9 * np.exp(-((x - 45) / 30) ** 2) + 1.5 * np.exp(-((x - 140) / 16) ** 2)
a.axhline(0, color=BLUE, lw=1)
a.plot(x, summer, color=OCHRE, label="summer")
a.plot(x, winter, "--", color=INK, label="winter")
a.text(28, 3.15, "berm")
a.text(140, 0.35, "bar", ha="center")
a.text(190, 0.15, "sea level", color=BLUE, ha="right", va="bottom", fontsize=8)
a.set_ylim(-4.2, 4)
a.set_xlim(0, 200)
a.set_xlabel("distance seaward")
a.set_ylabel("height")
a.set_xticks([])
a.set_yticks([])
a.legend(loc="lower left")
th = np.linspace(0, 20, 60)
Q = lambda H, t: 0.77 / (16 * 1.65 * 0.6) * np.sqrt(9.81 / 0.78) * H**2.5 * np.sin(2 * np.radians(t)) * 86400 / 1000
for H, c in [(1.5, RED), (1.0, BLUE), (0.5, GREEN)]:
    b.plot(th, Q(H, th), color=c)
    b.text(20.3, Q(H, 20), f"{H} m", color=c, va="center")
b.plot(5, Q(1, 5), "o", color=INK, ms=5)
b.set_xlim(0, 23)
b.set_ylim(0, 28)
b.set_xlabel("wave angle at breaking (degrees)")
b.set_ylabel("transport (1000 m³/day)")
save(fig)
