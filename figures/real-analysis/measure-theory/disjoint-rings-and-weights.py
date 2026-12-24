import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.8))
t = np.linspace(0, 2 * np.pi, 61)
radii = [0.7, 1.3, 1.9, 2.5]
for k in (3, 2, 1, 0):
    r = radii[k]
    c = [RED, BLUE, GREEN, OCHRE][k]
    a.fill(r * np.cos(t), r * np.sin(t), color="white", lw=0)
    a.fill(r * np.cos(t), r * np.sin(t), color=c, alpha=0.3, lw=0)
    a.plot(r * np.cos(t), r * np.sin(t), color=c, lw=1.4)
    a.text(0, 0 if k == 0 else (r + radii[k - 1]) / 2, f"$B_{k + 1}$", ha="center", va="center", color=INK)
bare(a)
a.text(-2.5, 2.4, "(a)")

n = np.arange(1, 13)
for d, c, lab in ((2, BLUE, "even numbers"), (3, RED, "multiples of three")):
    s = np.cumsum(np.where(n % d == 0, 0.5**n, 0))
    b.step(np.append(n, 13), np.append(s, s[-1]), where="post", color=c)
    lim = 1 / (2**d - 1)
    b.axhline(lim, color=c, lw=0.9, ls="--")
    b.text(12.9, lim + 0.012, f"$1/{2**d - 1}$", color=c, ha="right")
    b.text(12.9, lim - 0.035, lab, color=c, ha="right")
b.set_xlim(1, 13)
b.set_ylim(0, 0.4)
b.set_xlabel("$n$")
b.set_ylabel("measure up to $n$")
b.text(1.3, 0.375, "(b)")
fig.tight_layout()
save(fig)
