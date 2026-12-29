import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Powers' volumes per gram of cement (cm3/g): cement 0.32, gel 0.68 per gram reacted
fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
w, tot = 0.5, 0.82
a = np.array([0, 1.0])
un, gel = 0.32 * (1 - a) / tot, 0.68 * a / tot
p.fill_between(a, 0, un, color=INK, alpha=.45, lw=0)
p.fill_between(a, un, un + gel, color=BLUE, alpha=.35, lw=0)
p.plot(a, un, color=INK)
p.plot(a, un + gel, color=INK)
p.text(.05, .12, "unreacted\ncement", va="center")
p.text(.72, .4, "gel", ha="center")
p.text(.35, .77, "capillary pores", ha="center")
p.set(xlabel=r"degree of hydration $\alpha$", ylabel="volume fraction", xlim=(0, 1), ylim=(0, 1), xticks=[0, .5, 1], yticks=[0, .5, 1])
for al, ls, c in ((.3, "--", RED), (.5, "-.", INK), (.7, "-", BLUE)):
    r = np.linspace(.35, .8, 25)
    q.plot(r, 200 * (.68 * al / (.32 * al + r))**3, color=c, ls=ls, label=rf"$\alpha={al}$")
q.plot(.5, 200 * (.476 / .724)**3, "o", color=BLUE)
q.set(xlabel="water-cement ratio $w/c$", ylabel="strength (MPa)", xlim=(.35, .8), ylim=(0, 120), xticks=[.4, .5, .6, .7, .8], yticks=[0, 40, 80, 120])
q.legend(frameon=False)
fig.tight_layout()
save(fig)
