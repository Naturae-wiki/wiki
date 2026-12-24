import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save


def poles(kv):
    """Closed-loop poles of s^3 + 12 s^2 + 20 s + 20 Kv."""
    return np.roots([1, 12, 20, 20 * kv])


def step(kv, t):
    """Unit-step response by partial fractions."""
    p = poles(kv)
    d = np.polyder([1, 12, 20, 20 * kv])
    return 1 + sum(20 * kv / (r * np.polyval(d, r)) * np.exp(r * t) for r in p).real


CASES = [(4, BLUE, "-", "o"), (12, INK, "--", "s"), (15, RED, ":", "^")]
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
a.axvspan(0, 3, color=RED, alpha=0.10, lw=0)
a.axvline(0, color=INK, lw=1)
a.axhline(0, color=INK, lw=0.6)
for kv, c, ls, m in CASES:
    p = poles(kv)
    a.plot(p.real, p.imag, m, color=c, ms=7, ls="none", label=rf"$K_v={kv}$ s$^{{-1}}$")
a.set(xlim=(-14, 3), ylim=(-7, 7), xlabel=r"$\sigma$ (s$^{-1}$)", ylabel=r"$\omega$ (rad/s)", title="Closed-loop poles",
      xticks=[-12, -8, -4, 0], yticks=[-6, -3, 0, 3, 6])
a.legend(loc="upper left", frameon=False)
t = np.linspace(0, 5, 120)
for kv, c, ls, m in CASES:
    b.plot(t, step(kv, t), color=c, ls=ls, label=rf"$K_v={kv}$ s$^{{-1}}$")
b.set(xlim=(0, 5), ylim=(-2.2, 5), yticks=[-2, 0, 2, 4], xlabel="$t$ (s)", ylabel="output / step size", title="Step response")
b.legend(loc="upper left", frameon=False)
save(fig)
