"""Left: share of ice-free land held by the twelve orders of the USDA soil taxonomy. Right: sketches of a podzol, a chernozem
and a ferralsol."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, bare, save

P = dict(Entisols=16.3, Aridisols=12.7, Inceptisols=9.9, Alfisols=9.6, Gelisols=8.6, Ultisols=8.5, Oxisols=7.6,
         Mollisols=6.9, Spodosols=2.6, Vertisols=2.4, Histosols=1.2, Andisols=0.7)
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 5.0), gridspec_kw=dict(width_ratios=[1, 1.55], wspace=0.06))
fig.subplots_adjust(left=0.1, right=0.99, top=0.9, bottom=0.12)
n = list(P)
hi = {"Oxisols", "Mollisols", "Spodosols"}
a.barh(range(12), P.values(), color=[RED if k in hi else "#cfc6b6" for k in n], edgecolor=INK, lw=.7, height=.7)
a.set_yticks(range(12), n)
a.invert_yaxis()
a.set_xticks([0, 10])
a.set_xlim(0, 17.5)
a.set_xlabel("% of ice-free land")

S = [("Podzol", "Spodosol", [("O", .6, "#5a4a3a"), ("E", 1.7, "#f1ede4"), ("Bhs", 1.7, "#8a5236"), ("C", 3.0, "#dccfae")]),
     ("Chernozem", "Mollisol", [("Ah", 3.6, "#4c4037"), ("Bk", 1.7, "#cdb58c"), ("C", 1.7, "#e6d9b8")]),
     ("Ferralsol", "Oxisol", [("A", .9, "#8c6a55"), ("Bo", 6.1, "#c0633f")])]
for j, (nm, od, L) in enumerate(S):
    x, y = 3.3 * j, 0
    for h, t, c in L:
        b.fill_between([x, x + 1.7], y, y - t, facecolor=c, edgecolor=INK, lw=.9)
        b.text(x + 1.8, y - t / 2, h, va="center", fontsize=11)
        if h == "Bk":
            gx = x + np.array([.3, .8, 1.3, .55, 1.1])
            b.plot(gx, y - t * np.array([.3, .3, .3, .7, .7]), "o", mfc="white", mec=INK, ms=6, mew=.7)
        y -= t
    b.text(x + .85, .75, nm, ha="center", fontsize=12)
    b.text(x + .85, .2, od, ha="center", fontsize=10.5)
b.set_xlim(-.5, 9.3)
b.set_ylim(-7.4, 1.5)
b.axis("off")
save(fig)
