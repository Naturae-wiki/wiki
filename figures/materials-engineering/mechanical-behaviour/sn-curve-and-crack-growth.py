import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Model aluminium alloy: Basquin law, Goodman correction, Paris law (stresses in MPa, lengths in m)
sf, b, Rm = 850.0, -0.11, 480.0
C, m, KIc, Y, ds, a0 = 1e-10, 3, 35.0, 1.12, 120.0, 1e-3

fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
N = np.logspace(4, 8, 20)
s = sf * (2 * N) ** b
p.loglog(N, s, color=BLUE)
p.loglog(N, s * (1 - 150 / Rm), color=RED, ls="--")
p.text(1.3e5, 236, "zero mean", color=BLUE)
p.text(1.2e4, 118, "mean 150 MPa", color=RED)
n1 = 0.5 * (120 / (1 - 150 / Rm) / sf) ** (1 / b)
p.plot(n1, 120, "o", color=INK)
p.annotate("example", (n1, 120), xytext=(-14, -20), ha="right", textcoords="offset points")
p.set(xlabel="cycles to failure $N$", ylabel=r"stress amplitude $\sigma_a$ (MPa)", ylim=(60, 400))
p.set_yticks([60, 100, 200, 400], ["60", "100", "200", "400"])
p.minorticks_off()

B = C * (Y * ds * np.sqrt(np.pi)) ** m
ac = (KIc / (Y * ds)) ** 2 / np.pi
for start, col, ls in ((a0, BLUE, "-"), (a0 / 2, RED, "--")):
    a = np.geomspace(start, ac, 28)
    n = 2 / B * (start**-0.5 - a**-0.5)
    q.plot(n / 1e3, a * 1e3, color=col, ls=ls)
    q.plot(n[-1] / 1e3, ac * 1e3, "x", color=col, ms=9, mew=2)
q.axhline(ac * 1e3, color=INK, lw=1, ls=":")
q.text(8, 5.6, "1 mm", color=BLUE)
q.text(34, 5.6, "0.5 mm", color=RED)
q.set(xlabel="thousands of cycles", ylabel="crack length $a$ (mm)", xlim=(0, 62), ylim=(0, 25))
fig.tight_layout()
save(fig)
