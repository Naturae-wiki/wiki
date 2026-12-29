import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, 1, 120)
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
for n, c in ((1, BLUE), (2, OCHRE), (3, RED)):
    a.plot(x, np.sqrt(2) * np.sin((n - 0.5) * np.pi * x), color=c, label=f"$n={n}$")
a.set_ylim(-1.6, 2.5)
a.legend(ncol=3, loc="upper center")
a.set_xlabel("$x$")
a.set_ylabel("$e_n(x)$")
n = np.arange(1, 9)
b.semilogy(n, 1 / ((n - 0.5) * np.pi) ** 2, "o", color=BLUE)
b.set_xlabel("$n$")
b.set_ylabel(r"$\lambda_n$")
b.set_xticks(n)
save(fig)
