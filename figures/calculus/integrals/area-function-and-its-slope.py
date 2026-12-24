import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = lambda t: 1 + 0.6 * np.sin(t)
F = lambda t: t + 0.6 * (1 - np.cos(t))  # integral of f from 0 to t
c, h = 2.4, 0.35
t = np.linspace(0, 4, 100)
fig, (l, r) = plt.subplots(1, 2, figsize=(7.4, 3.4))
s = np.linspace(0, c, 60)
w = np.linspace(c, c + h, 10)
l.fill_between(s, f(s), color=BLUE, alpha=0.3, lw=0)
l.fill_between(w, f(w), color=RED, alpha=0.5, lw=0)
l.plot(t, f(t), color=INK)
l.text(1.2, 0.6, "$F(x)$", ha="center", color=BLUE, fontsize=13)
l.text(3.4, 1.4, "$f$", fontsize=13)
l.set_xticks([0, c, c + h], ["$a$", "$x$", "   $x+h$"])
l.set_yticks([])
l.set_xlim(0, 4)
l.set_ylim(0, 1.9)
r.plot(t, F(t), color=BLUE)
u = np.array([c - 1, c + 1])
r.plot(u, F(c) + f(c) * (u - c), color=RED, lw=1.5)
r.plot([c, c], [0, F(c)], color=INK, lw=0.8, ls=":")
r.plot([c], [F(c)], "o", color=INK, ms=5)
r.text(0.3, 4.0, "slope $f(x)$", color=RED, fontsize=11)
r.text(3.5, 3.7, "$F$", color=BLUE, fontsize=13)
r.set_xticks([0, c], ["$a$", "$x$"])
r.set_yticks([])
r.set_xlim(0, 4)
r.set_ylim(0, 5.2)
fig.tight_layout()
save(fig)
