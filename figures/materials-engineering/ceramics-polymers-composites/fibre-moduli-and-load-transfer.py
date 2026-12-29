import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Model carbon-epoxy: moduli in GPa, fibre stress relative to its strength, lengths in units of the critical length
Ef, Em, S = 230.0, 3.0, 1.0
fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
V = np.linspace(0, 0.8, 30)
p.plot(V, V * Ef + (1 - V) * Em, color=BLUE)
p.plot(V, 1 / (V / Ef + (1 - V) / Em), color=RED, ls="--")
p.plot(0.6, 0.6 * Ef + 0.4 * Em, "o", color=BLUE)
p.plot(0.6, 1 / (0.6 / Ef + 0.4 / Em), "s", color=RED)
p.text(0.33, 105, "along", color=BLUE, ha="right")
p.text(0.4, 14, "across", color=RED)
p.set(xlabel="fibre fraction $V_f$", ylabel="modulus (GPa)", xlim=(0, 0.8), ylim=(0, 200), xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 50, 100, 150, 200])

for L, col, ls, off, name in ((0.5, RED, "--", 0, r"$l_c/2$"), (1, INK, "-.", 0.8, r"$l_c$"), (3, BLUE, "-", 2.1, r"$3\,l_c$")):
    r = min(L, 1) / 2
    top = S * min(L, 1)
    q.plot([off, off + r, off + L - r, off + L], [0, top, top, 0], color=col, ls=ls)
    q.text(off + L / 2, top + 0.03, name, ha="center", color=col)
q.set(xlabel="position along fibre / $l_c$", ylabel="fibre stress / strength", ylim=(0, 1.15), xlim=(-0.1, 5.3), yticks=[0, 0.5, 1])
fig.tight_layout()
save(fig)
