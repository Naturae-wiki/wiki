import sys
from pathlib import Path
from fractions import Fraction
from math import factorial, isqrt, log10
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def lg(x):  # log10 of a positive fraction
    return log10(x.numerator) - log10(x.denominator)
r2 = Fraction(isqrt(2*10**120), 10**60)
lam = sum(Fraction(1, 10**factorial(n)) for n in range(1, 6))
p, q, A = 1, 1, []
while q < 10**7:
    A.append((log10(q), -lg(abs(r2 - Fraction(p, q)))))
    p, q = p + 2*q, p + q
B = [(factorial(k), -lg(lam - sum(Fraction(1, 10**factorial(n)) for n in range(1, k+1)))) for k in (1, 2, 3)]
fig, ax = plt.subplots(figsize=(6, 3.8))
t = np.array([0, 7])
ax.plot(t, 2*t, color=BLUE, lw=.8, ls="--")
ax.plot(*zip(*A), "o", color=BLUE, ms=4)
ax.plot(*zip(*B), "s-", color=RED, ms=6, lw=1)
ax.text(5.1, 8, r"$\sqrt{2}$", color=BLUE)
ax.text(4.6, 21, r"$\lambda$", color=RED)
ax.set_xlim(0, 7); ax.set_ylim(0, 26)
ax.set_xlabel(r"$\log_{10} q$"); ax.set_ylabel(r"$-\log_{10}\,|\alpha-p/q|$")
save(fig)
