import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

from math import erf, sqrt
rng = np.random.default_rng(5)
mu, s, n = 20000.0, 4.0, 5          # micrometres
data = rng.normal(mu, s, (30, n))
data[15:] += s                       # the mean shifts by one sigma after subgroup 15
xb = data.mean(axis=1) - mu
L = 3 * s / sqrt(n)
print("limits", L, "outside at", [i + 1 for i in range(30) if abs(xb[i]) > L])
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw={"width_ratios": [1.5, 1]})
i = np.arange(1, 31)
a.plot(i, xb, "-o", color=INK, lw=1, ms=4, markevery=1)
out = np.abs(xb) > L
a.plot(i[out], xb[out], "s", mfc="none", mec=RED, ms=11, mew=1.6)
a.axhline(0, color=BLUE, lw=1)
for y in (-L, L):
    a.axhline(y, color=BLUE, lw=1.3, ls="--")
a.axvline(15.5, color=OCHRE, lw=1.2, ls=":")
a.text(15.1, -7.6, "mean shifts", ha="right", color=OCHRE, fontsize=9)
a.text(0.6, L + 0.3, "UCL", color=BLUE, fontsize=9)
a.text(0.6, -L - 1.0, "LCL", color=BLUE, fontsize=9)
a.set(xlabel="subgroup number", ylabel="subgroup mean − 20 mm (µm)", ylim=(-8.5, 10.5), xlim=(0, 31))
a.set_xticks([0, 10, 20, 30]); a.set_yticks([-5, 0, 5])
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
d = np.linspace(0, 3, 31)
for m, ls, c in ((1, "--", RED), (5, "-", BLUE)):
    p = [Phi(-3 + x * sqrt(m)) + Phi(-3 - x * sqrt(m)) for x in d]
    b.semilogy(d, 1 / np.array(p), ls, color=c, lw=1.8)
b.text(1.5, 22, "n = 1", color=RED); b.text(0.32, 5, "n = 5", color=BLUE)
b.plot([0], [370.4], "o", color=INK, ms=5, clip_on=False); b.text(0.12, 400, "370: false alarms", fontsize=9)
b.set(xlabel="shift of the mean / σ", ylabel="average run length", xlim=(0, 3), ylim=(0.9, 700))
b.set_yticks([1, 10, 100], ["1", "10", "100"]); b.set_xticks([0, 1, 2, 3]); b.minorticks_off()
fig.tight_layout()
save(fig)
