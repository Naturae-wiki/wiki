import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def primes_to(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.flatnonzero(s)
P = primes_to(10**6)

def li(x):  # Ramanujan-type power series: gamma + log log x + sum (log x)^k/(k k!)
    u, term, s = np.log(x), 1.0, 0.5772156649015329 + np.log(np.log(x))
    for k in range(1, 120):
        term = term*u/k
        s = s + term/k
    return s

x = np.logspace(1.5, 6, 150)
pi = np.searchsorted(P, x, side="right")
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.axhline(1, color=INK, lw=.8, ls="--")
ax.plot(x, pi*np.log(x)/x, color=RED, lw=1.6)
ax.plot(x, pi/li(x), color=BLUE, lw=1.6)
ax.text(2e4, 1.15, r"$\pi(x)\,/\,(x/\log x)$", color=RED)
ax.text(2e4, .93, r"$\pi(x)\,/\,\mathrm{li}(x)$", color=BLUE)
ax.set_xscale("log"); ax.set_xlim(30, 1e6); ax.set_ylim(.7, 1.3)
ax.set_xlabel(r"$x$"); ax.set_ylabel("ratio")
save(fig)
