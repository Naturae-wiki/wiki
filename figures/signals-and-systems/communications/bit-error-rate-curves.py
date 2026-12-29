"""Decision between two levels in Gaussian noise, and bit error rate curves with simulated points."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

from math import erfc


def Q(x):
    return np.array([0.5 * erfc(v / 2 ** 0.5) for v in np.atleast_1d(x)])


fig, ax = plt.subplots(1, 2, figsize=(8.4, 4.4), gridspec_kw=dict(width_ratios=[1, 1.25]))
a = ax[0]
s = (1 / (2 * 10 ** 0.4)) ** 0.5  # Eb/N0 = 4 dB, sqrt(Eb) = 1
r = np.linspace(-3, 3, 73)
g = lambda m: np.exp(-(r - m) ** 2 / (2 * s * s)) / (s * (2 * np.pi) ** 0.5)
a.plot(r, g(1), color=INK)
a.plot(r, g(-1), "--", color=BLUE)
m = r <= 1e-9
a.fill_between(r[m], g(1)[m], color=RED, alpha=0.7, lw=0)
a.plot([0, 0], [0, 0.55], ":", color=INK, lw=1)
a.text(1, 0.95, "sent 1", ha="center")
a.text(-1, 0.95, "sent 0", ha="center", color=BLUE)
a.text(0, 0.6, "error", color=RED, ha="center")
a.set(xlabel=r"$r/\sqrt{E_b}$", ylabel="density", ylim=(0, 1.12), xticks=[-1, 0, 1], yticks=[0, 1])
b = ax[1]
d = np.linspace(0, 16, 25)
e = 10 ** (d / 10)
for y, c, ls, lab in ((Q((2 * e) ** 0.5), INK, "-", "QPSK"),
                         (Q(e ** 0.5), GREEN, ":", "orthogonal"),
                         (0.75 * Q((0.8 * e) ** 0.5), RED, "--", "16-QAM"),
                         (7 / 12 * Q((2 / 7 * e) ** 0.5), BLUE, "-.", "64-QAM")):
    k = y > 3e-8
    b.semilogy(d[k], y[k], ls, color=c, label=lab)
rng = np.random.default_rng(1)
N = 400000
for db in (0, 2, 4, 6, 8):
    x = 1 + rng.normal(0, (0.5 / 10 ** (db / 10)) ** 0.5, N)
    b.plot(db, np.mean(x < 0), "o", color=INK, ms=5)
for db in (0, 2, 4, 6, 8, 10):
    # one axis of Gray-coded 16-QAM: levels -3, -1, 1, 3; mean energy per axis 5 = 2 Eb
    i = rng.integers(0, 4, N)
    x = 2 * i - 3 + rng.normal(0, (0.5 * 2.5 / 10 ** (db / 10)) ** 0.5, N)
    q = np.clip(np.round((x + 3) / 2), 0, 3).astype(int)
    gray = np.array([0, 1, 3, 2])
    z = gray[i] ^ gray[q]
    b.plot(db, np.mean((z & 1) + (z >> 1)) / 2, "s", color=RED, ms=5)
b.set(xlim=(-0.4, 16), ylim=(1e-7, 0.4), xlabel="$E_b/N_0$ (dB)", ylabel="$P_b$", xticks=[0, 4, 8, 12, 16], yticks=[1e-7, 1e-5, 1e-3, 1e-1])
b.minorticks_off()
b.legend(frameon=False, loc="lower left", fontsize=10, handlelength=2.4)
fig.tight_layout()
save(fig)
