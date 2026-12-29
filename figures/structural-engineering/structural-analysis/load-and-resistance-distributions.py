import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Normal densities of load effect S and resistance R of the hanger (kN), with characteristic and design values.
A = np.pi * 32**2 / 4 / 1000
R, sR = 275 / (1 - 1.645 * .07) * A, .10 * 275 / (1 - 1.645 * .07) * A
S, sS = 145., np.hypot(8, 13)
fig, a = plt.subplots(figsize=(8, 4))
x = np.linspace(80, 350, 100)
g = lambda x, m, s: np.exp(-(x - m)**2 / 2 / s**2) / s / np.sqrt(2 * np.pi)
a.plot(x, g(x, S, sS), color=BLUE, lw=2)
a.plot(x, g(x, R, sR), color=RED, lw=2, ls=(0, (5, 1.5)))
o = np.minimum(g(x, S, sS), g(x, R, sR))
a.fill_between(x, 0, o, color=INK, alpha=.35, lw=0)
a.text(S - 17, .0225, "load effect $S$", color=BLUE, ha="right")
a.text(R + 22, .0125, "resistance $R$", color=RED)
for v, h, t, c, ha in ((140, .0285, "$E_k$ = 140", BLUE, "right"), (198, .0245, "$E_d$ = 198", BLUE, "right"),
                   (A * 275, .0215, "$R_d$ = 221", RED, "left")):
    a.plot([v, v], [0, h], color=c, lw=1.2, ls=":" if c == RED else "-")
    a.text(v + (-3 if ha == "right" else 3), h, t, color=c, ha=ha, va="top")
a.annotate("overlap", (191, .0008), (228, .0028), ha="left", arrowprops=dict(arrowstyle="-", lw=.8, color=INK), fontsize=10)
a.set(xlim=(80, 350), ylim=(0, .03), yticks=[], xlabel="axial force (kN)", ylabel="probability density")
save(fig)
