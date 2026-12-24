"""Losses and efficiency of the 20 kVA example transformer against load."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

S, P0, PSC = 20e3, 120.0, 300.0
x = np.linspace(0.02, 1.25, 70)
xm = np.sqrt(P0/PSC)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7))
a.plot(x, P0 + 0*x, color=INK, ls="--"); a.plot(x, PSC*x**2, color=RED)
a.plot(xm, P0, "o", color=BLUE)
a.text(0.04, 133, "core loss", color=INK); a.text(0.98, 215, "copper\nloss", color=RED)
a.axvline(xm, color=BLUE, lw=1, ls=":")
a.set(xlabel="load $x$ (fraction of rated current)", ylabel="loss (W)", xlim=(0, 1.25), ylim=(0, 480))
for pf, col, ls in ((1.0, BLUE, "-"), (0.8, RED, "--")):
    eta = lambda u: 100*u*S*pf/(u*S*pf + P0 + PSC*u**2)
    b.plot(x, eta(x), color=col, ls=ls); b.plot(xm, eta(xm), "o", color=col)
b.axvline(xm, color=BLUE, lw=1, ls=":")
b.text(0.75, 98.45, r"$\cos\varphi = 1$", color=BLUE); b.text(0.75, 96.5, r"$\cos\varphi = 0.8$", color=RED)
b.set(xlabel="load $x$ (fraction of rated current)", ylabel="efficiency (%)", xlim=(0, 1.25), ylim=(90, 99))
b.set_yticks([90, 92, 94, 96, 98])
for ax in (a, b):
    ax.set_xticks([0, 0.5, 1])
fig.tight_layout()
save(fig)
