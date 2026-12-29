"""Argon loss from a sphere: concentration profile and the age spectrum it gives (model)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = np.arange(1, 4000)[:, None]
g = lambda t: (6 / np.pi**2 * np.exp(-(n * np.pi) ** 2 * np.atleast_1d(t)) / n**2).sum(0)   # fraction kept, uniform start
L = 5.5305e-4                                    # decay constant, 1/Myr
lo, hi = 1e-6, 0.2                               # find the heating that removes 25 %
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid)[0] > 0.75 else (lo, mid)
t1 = lo
grow = lambda a, b: np.exp(L * a) - np.exp(L * b)
old, new = grow(100, 20), grow(20, 0)
F = np.array([0, .04, .08, .13, .2, .3, .4, .5, .6, .7, .8, .9, 0.9999])   # cumulative 39Ar released
def inv(q):
    a, b = 0.0, 3.0
    for _ in range(70):
        m = (a + b) / 2
        a, b = (m, b) if 1 - g(m)[0] < q else (a, m)
    return a
T = np.array([0] + [inv(q) for q in F[1:]])
rel = old * (g(t1) - g(t1 + T)) + new * (1 - g(T))
ages = np.log(1 + np.diff(rel) / np.diff(1 - g(T))) / L
total = np.log(1 + old * g(t1)[0] + new) / L
print("tau", t1, "steps", ages.round(1), "total gas", total)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.2))
r = np.linspace(1e-3, 1, 21)
k = np.arange(1, 400)[:, None]
C = (2 * (-1.0) ** (k + 1) * np.sin(k * np.pi * r) / (k * np.pi * r) * np.exp(-(k * np.pi) ** 2 * t1)).sum(0)
scale = grow(100, 0)
a.plot(r, np.full_like(r, old / scale), color=INK, ls=":", label="before heating")
a.plot(r, old * C / scale, color=RED, ls="--", label="just after")
a.plot(r, (old * C + new) / scale, color=BLUE, label="today")
a.set_xlabel("distance / radius"); a.set_ylabel("argon-40")
a.set_ylim(0, 1.3); a.set_yticks([0, 0.5, 1]); a.set_xticks([0, 0.5, 1]); a.set_xlim(0, 1)
a.legend(frameon=False, loc="upper left", fontsize=9)
a.set_title("In the grain")
b.stairs(ages, F * 100, color=BLUE, lw=2.4, baseline=None)
b.axhline(100, color=INK, ls=":"); b.text(2, 102, "undisturbed grain")
b.axhline(total, color=OCHRE, ls="-.", lw=1.4); b.text(99, total - 2, f"K-Ar age {total:.0f} Ma", va="top", ha="right", color=OCHRE)
b.axhline(20, color=RED, ls="--", lw=1.2); b.text(99, 22, "heating at 20 Ma", color=RED, ha="right")
b.set_xlim(0, 100); b.set_ylim(0, 115); b.set_yticks([0, 20, 40, 60, 80, 100]); b.set_xticks([0, 50, 100])
b.set_xlabel("argon-39 released (%)"); b.set_ylabel("apparent age (Ma)")
b.set_title("In the laboratory")
fig.tight_layout()
save(fig)
