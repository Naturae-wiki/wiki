import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
E = np.array([0, 4500])
for t, c in ((2.3, RED), (1.65, INK), (1.0, BLUE)):
    k = t / 3664
    a.plot(E, k * E, color=c)
    a.text(4550, k * 4500, f"{t:g}", color=c, va="center")
a.plot(2390, 2390 * 1.65 / 3664, "o", color=INK)
a.text(2470, 0.99, "2019", va="top")
a.text(4500, 3.05, "K per 1000 GtC", ha="right")
a.set(xlabel=r"cumulative emissions (GtCO$_2$)", ylabel="warming (K)", xlim=(0, 5100), ylim=(0, 3.3))
a.text(0.02, 0.97, "(a)", transform=a.transAxes, va="top")
p = [17, 33, 50, 66, 83]
for y, c, l in (([2300, 1700, 1350, 1150, 900], RED, "2.0 °C"), ([1450, 1050, 850, 700, 550], OCHRE, "1.7 °C"),
                ([900, 650, 500, 400, 300], BLUE, "1.5 °C")):
    b.plot(p, y, "o-", color=c)
    b.text(86, y[-1], l, color=c, va="center")
b.set(xlabel="probability of staying below (%)", ylabel=r"budget from 2020 (GtCO$_2$)", xlim=(10, 102), ylim=(0, 2500),
      xticks=p)
b.text(0.97, 0.97, "(b)", transform=b.transAxes, va="top", ha="right")
save(fig)
