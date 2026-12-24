"""Output of an LTI system as a sum of shifted impulse responses, and an RC pulse response."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, ax = plt.subplots(2, 1, figsize=(6.4, 6.0))
a = ax[0]
n = np.arange(0, 9)
x = [1, 2, 1.5]
total = np.zeros(len(n))
for k, (c, m, col) in enumerate(zip(x, "s^D", (BLUE, RED, INK))):
    part = np.where(n >= k, c * 0.5 ** (n - k + 0.0), 0)
    total += part
    a.plot(n[k:], part[k:], m, color=col, ms=5, ls=":", lw=1, label=f"$x[{k}]\\,h[n-{k}]$".replace("n-0", "n"))
a.vlines(n, 0, total, color=INK, lw=0.8)
a.plot(n, total, "o", mfc="none", mec=INK, ms=8, label="sum $y[n]$")
a.set_xlabel("sample index $n$"); a.set_ylabel("amplitude"); a.legend(frameon=False)
a.set_ylim(0, 3.1)

a = ax[1]
a.plot([-1, 0, 0, 2, 2, 7], [0, 0, 5, 5, 0, 0], color=INK, ls="--", lw=1.2, label="input $x(t)$")
t1 = np.linspace(0, 2, 30); t2 = np.linspace(2, 7, 40)
a.plot(np.r_[-1, t1, t2], np.r_[0, 5 * (1 - np.exp(-t1)), 5 * (1 - np.exp(-2)) * np.exp(-(t2 - 2))],
       color=RED, lw=1.8, label="output $y(t)$")
a.set_xlabel("time (ms)"); a.set_ylabel("voltage (V)"); a.legend(frameon=False)
fig.tight_layout()
save(fig)
