"""Raised-cosine spectra and pulses, and binary eye diagrams, for roll-off 0.25 and 1."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

def pulse(t, a):
    """Raised-cosine pulse; t in symbol periods."""
    d = 1 - (2 * a * t) ** 2
    ok = abs(d) > 1e-6
    safe = np.where(ok, d, 1)
    return np.where(ok, np.sinc(t) * np.cos(np.pi * a * t) / safe, np.pi / 4 * np.sinc(t))


def spec(f, a):
    """Spectrum divided by T; f in units of 1/T."""
    x = np.clip((abs(f) - (1 - a) / 2) / a, 0, 1)
    return 0.5 * (1 + np.cos(np.pi * x))


fig, ax = plt.subplots(2, 2, figsize=(8, 6.6))
h = np.r_[np.linspace(0, 0.375, 7), np.linspace(0.4, 0.625, 10), np.linspace(0.7, 1.1, 8)]
f = np.r_[-h[:0:-1], h]
t = np.linspace(-4, 4, 65)
for a, c, ls in ((0.25, INK, "-"), (1, RED, "--")):
    ax[0, 0].plot(f, spec(f, a), ls, color=c, label=rf"$\alpha={a}$")
    ax[0, 1].plot(t, pulse(t, a), ls, color=c)
ax[0, 0].plot([-0.5, 0.5], [0.5, 0.5], "o", color=BLUE, ms=6)
ax[0, 0].legend(frameon=False, loc="upper right", fontsize=10, handlelength=1.6, borderaxespad=0)
ax[0, 0].set(xlabel="$fT$", ylabel="$P(f)/T$", xticks=[-1, 0, 1], yticks=[0, 1], ylim=(0, 1.3))
k = np.arange(-4, 5)
ax[0, 1].plot(k, k == 0, "o", color=BLUE, ms=5, zorder=5)
ax[0, 1].axhline(0, color=INK, lw=0.5)
ax[0, 1].set(xlabel="$t/T$", ylabel="$p(t)$", xticks=[-3, 0, 3], yticks=[0, 1])
rng = np.random.default_rng(8)
u = np.linspace(-1, 1, 21)
bits = rng.choice([-1, 1], (12, 41))
for x, a in zip(ax[1], (0.25, 1)):
    y = np.array([sum(b[j] * pulse(u - (j - 20), a) for j in range(41)) for b in bits])
    gap = np.full((len(bits), 1), np.nan)  # breaks the line between traces
    x.plot(np.tile(np.r_[u, np.nan], len(bits)), np.hstack([y, gap]).ravel(), color=INK, lw=0.8)
    x.axvline(0, color=BLUE, ls=":", lw=1.8)
    x.set_title(rf"eye, $\alpha={a}$", loc="left")
    x.set(xlabel="$t/T$", xlim=(-1, 1), ylim=(-2.1, 2.1), xticks=[-1, 0, 1], yticks=[-1, 1])
ax[1, 0].set_ylabel("signal")
fig.tight_layout()
save(fig)
