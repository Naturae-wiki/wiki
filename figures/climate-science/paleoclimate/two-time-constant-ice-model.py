import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Synthetic forcing: a 21 kyr cycle whose amplitude follows an invented eccentricity curve.
t = np.arange(-3000, 0.1, 0.5)  # thousand years
ecc = 0.0275 + sum(A * np.cos(2 * np.pi * t / P) for A, P in ((0.011, 405), (0.009, 95), (0.0065, 124)))
x = ecc / 0.0275 * np.sin(2 * np.pi * t / 21)


def ice(tau_melt, tau_grow):
    v = np.zeros_like(t)
    for i in range(1, len(t)):
        d = -x[i - 1] - v[i - 1]
        v[i] = v[i - 1] + 0.5 * d / (tau_grow if d > 0 else tau_melt)
    return v


def amplitude(s, P):
    k = t >= -2835  # seven long eccentricity cycles
    z, w = s[k] - s[k].mean(), np.hanning(k.sum())
    return 2 * abs(np.sum(w * z * np.exp(-2j * np.pi * t[k] / P))) / w.sum()


lin, non = ice(10, 10), ice(5, 40)
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 5.2), gridspec_kw=dict(height_ratios=[1.3, 1]))
k = (t >= -350) & (np.arange(len(t)) % 4 == 0)
a.plot(t[k], x[k], color=OCHRE, lw=0.9, label="summer sunlight")
a.plot(t[k], non[k], color=BLUE, label="ice volume")
a.set(xlim=(-350, 0), ylim=(-2.1, 2.9), xlabel="model time (kyr)", ylabel="scaled units")
a.legend(loc="upper center", ncol=2, frameon=False)
a.text(0, 1.03, "(a) unequal times (5, 40 kyr)", transform=a.transAxes, fontsize=10)
P = (21, 95, 124, 405)
q = np.arange(4)
b.bar(q - 0.18, [amplitude(lin, p) for p in P], 0.34, color=GREEN, label="equal times (10, 10 kyr)")
b.bar(q + 0.18, [amplitude(non, p) for p in P], 0.34, color=BLUE, label="unequal times (5, 40 kyr)")
b.set(xticks=q, xticklabels=[str(p) for p in P], xlabel="period (kyr)", ylabel="amplitude", ylim=(0, 0.5))
b.legend(loc="upper right", frameon=False)
b.text(0, 1.03, "(b) response by period", transform=b.transAxes, fontsize=10)
fig.tight_layout()
save(fig)
