"""Decay of dissolved iron away from a source, and mean iron concentrations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 1000, 80)
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.7), layout="constrained")
for tau, c in ((100, RED), (200, OCHRE), (10000, BLUE)):
    a.plot(t, np.exp(-t / tau), color=c)
a.text(20, 0.08, "100 yr", color=RED)
a.text(260, 0.32, "iron, 200 yr", color=OCHRE)
a.text(980, 0.83, "nitrate, 10 000 yr", color=BLUE, ha="right")
a.set_xlabel("time since leaving the source (yr)")
a.set_ylabel("fraction left")
a.set_ylim(0, 1.05)
v = [0.07, 0.76, 4.8 / 1.025]
e = [0.04, 0.25, 0]
for i, c in enumerate((BLUE, INK, RED)):
    b.errorbar(i, v[i], yerr=e[i] or None, fmt="o", color=c, capsize=4)
b.set_yscale("log")
b.set_ylim(0.02, 10)
b.set_xlim(-0.5, 2.5)
b.set_xticks(range(3), ["above\n200 m", "below\n500 m", "fertilised\npatch"])
b.set_ylabel("dissolved iron (nmol/kg)")
save(fig)
