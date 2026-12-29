"""Left: steady profile of the model river (100 km long) and its state after a 100 m fall of base level.
Right: slope against drainage area. Stream-power model with m = 0.5, n = 1, U = 0.5 mm/yr, K = 1e-5 per year,
Hack's law L = 1.3 A^0.6 (km)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

U, K, LEN = 5e-4, 1e-5, 100.0


def tau(x):
    """Years for a signal to travel from the mouth to a point x km from the divide."""
    c = (1 / 1.3) ** (5 / 6) * 1000  # sqrt(A in m^2) = c x^(5/6)
    return 1000 / (K * c) * 6 * (LEN ** (1 / 6) - x ** (1 / 6))


x = np.r_[np.linspace(1, 10, 12), np.linspace(14, 100, 16)]
z = U * tau(x)
if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.3), layout="constrained", width_ratios=[1.5, 1])
    a.plot(x, z, color=INK, lw=2)
    for t, col, ls in ((1e5, BLUE, "--"), (3e5, RED, "-.")):
        lo, hi = 1.0, 100.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if tau(mid) > t else (lo, mid)
        s = np.r_[lo, x[x > lo]]
        a.plot(np.r_[lo, s], np.r_[U * tau(lo), U * tau(s) - 100], color=col, lw=1.8, ls=ls)
        a.annotate(f"{t / 1e3:.0f},000 years", (lo, U * tau(lo) - 50), (lo + 9, U * tau(lo) + 45), color=col, fontsize=11,
                   arrowprops=dict(arrowstyle="-", color=col, lw=.8))
    a.annotate("before the fall", (8, U * tau(8)), (18, 420), fontsize=11, arrowprops=dict(arrowstyle="-", color=INK, lw=.8))
    a.axhline(0, color=INK, lw=.7, ls=":")
    a.set(xlim=(0, 101), ylim=(-120, 500), xlabel="distance from the divide (km)", ylabel="height (m)",
          xticks=[0, 50, 100], yticks=[-100, 0, 200, 400])
    A = np.array([1e6, 1e9])
    b.loglog(A / 1e6, U / K * A ** -.5, color=INK, lw=2)
    b.loglog(A / 1e6, 2 * U / K * A ** -.5, color=RED, lw=2, ls="--")
    b.text(1.6, .017, "$U$", fontsize=12)
    b.text(12, .042, "$2U$", fontsize=12, color=RED)
    b.set(xlabel="drainage area (km²)", ylabel="channel slope", xticks=[1, 10, 100, 1000], yticks=[.001, .01, .1], ylim=(.001, .2))
    b.minorticks_off()
    save(fig)
