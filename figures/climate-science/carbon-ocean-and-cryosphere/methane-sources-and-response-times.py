import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 3.5))
names = ["burning", "fossil fuels", "natural", "agriculture\nand waste"]
vals = [27, 115, 205, 228]
p.barh(names, vals, color=[OCHRE, INK, GREEN, RED])
for i, v in enumerate(vals):
    p.text(v + 5, i, str(v), va="center", fontsize=9)
p.set_xlim(0, 270)
p.set_xlabel(r"Tg CH$_4$ per year")
p.set_title("(a)", loc="left")
t = np.linspace(0, 200, 100)
for tau, col, lab, x, y in ((12, RED, "methane", 45, 0.9), (117, BLUE, "nitrous oxide", 105, 0.5)):
    q.plot(t, 1 - np.exp(-t / tau), color=col)
    q.text(x, y, lab, color=col)
q.set_ylim(0, 1.05)
q.set_xlabel("years after the step")
q.set_ylabel("fraction of final change")
q.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
