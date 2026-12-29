"""Concordia with a computed discordia line, and age error against age for the two clocks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

L8, L5 = np.log(2) / 4468, np.log(2) / 704  # per million years


def ratios(t):
    return np.exp(L5 * t) - 1, np.exp(L8 * t) - 1


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.1), gridspec_kw=dict(width_ratios=[1.35, 1]))
t = np.linspace(0, 3000, 31)
a.plot(*ratios(t), color=INK, lw=1.8)
for ti in range(500, 3001, 500):
    x, y = ratios(ti)
    a.plot(x, y, "o", color=INK, ms=3.5)
    if ti > 500:
        a.text(x - .25, y + .012, str(ti), ha="right", fontsize=9)
x0, y0 = ratios(500)
x1, y1 = ratios(2700)
a.plot([x0, x1], [y0, y1], "--", color=RED, lw=1.5)
for f in (.3, .6):
    a.plot(x1 + f * (x0 - x1), y1 + f * (y0 - y1), "s", color=RED, ms=7)
    a.text(x1 + f * (x0 - x1) + .4, y1 + f * (y0 - y1) - .035, f"{int(f*100)}% lost", color=RED, fontsize=9)
a.plot([x0, x1], [y0, y1], "o", mfc="white", mec=RED, ms=8)
a.annotate("2700 Ma\nformed", (x1, y1), (14.2, .44), fontsize=9, color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=.7))
a.annotate("500 Ma\nlead loss", (x0, y0), (2.6, .03), fontsize=9, color=RED, va="center", arrowprops=dict(arrowstyle="-", color=RED, lw=.7))
a.text(2.6, .47, "concordia", fontsize=9, ha="center")
a.set(xlabel="²⁰⁷Pb/²³⁵U", ylabel="²⁰⁶Pb/²³⁸U", xlim=(0, 18.5), ylim=(0, .62), xticks=[0, 5, 10, 15], yticks=[0, .3, .6])

t = np.linspace(20, 4400, 25)
r5, r8 = ratios(t)
b.plot(t, .001 * r8 / (L8 * (1 + r8)), color=BLUE)
slope = L5 * (1 + r5) / r5 - L8 * (1 + r8) / r8
b.plot(t, .001 / slope, "--", color=RED)
b.text(4350, 3.32, "206/238", color=BLUE, ha="right", fontsize=9)
b.text(700, 2.45, "207/206", color=RED, fontsize=9)
b.set(xlabel="age (Ma)", ylabel="age error (Myr)", xlim=(0, 4500), ylim=(0, 3.7), xticks=[0, 2000, 4000], yticks=[0, 1, 2, 3])
fig.tight_layout()
save(fig)
