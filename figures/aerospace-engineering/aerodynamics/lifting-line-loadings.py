import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Prandtl's lifting line solved by collocation for an untwisted rectangular wing, aspect
# ratio 8, section lift slope 2 pi, against the elliptic loading with the same lift.
AR, N = 8, 40


def rectangular(AR):
    """Ratios A_n / A_1 for odd n = 1, 3, 5, ..."""
    th = (np.arange(N) + 0.5) * np.pi / (2 * N)
    n = 2 * np.arange(N) + 1
    s = np.sin(np.outer(th, n))
    M = s * (2 * AR / np.pi + n / np.sin(th)[:, None])
    A = np.linalg.solve(M, np.ones(N))
    return n, A / A[0], np.pi * AR * A[0]


if __name__ == "__main__":
    n, r, slope = rectangular(AR)
    print("rect: 1/e", (n * r**2).sum(), "e", 1 / (n * r**2).sum(), "slope", slope, "elliptic", 2 * np.pi / (1 + 2 / AR))
    th = np.linspace(0.0, np.pi, 41)
    ti = np.linspace(0.12, np.pi - 0.12, 31)
    g = np.sin(np.outer(th, n)) @ r
    w = (np.sin(np.outer(ti, n)) @ (n * r)) / np.sin(ti)
    print("centre w", w[15], "G", g[20], "w at", np.cos(ti[0]), w[0])
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.4), layout="constrained")
    a.plot(np.cos(th), np.sin(th), color=INK)
    a.plot(np.cos(th), g, color=RED, ls="--")
    a.set(ylabel=r"circulation $\Gamma/\Gamma_0$", ylim=(0, 1.15))
    a.text(0, 1.03, "elliptic", ha="center")
    a.text(0, 0.72, "rectangular wing\n(dashed)", ha="center", va="center", color=RED)
    b.axhline(1, color=INK)
    b.plot(np.cos(ti), w, color=RED, ls="--")
    b.set(ylabel=r"downwash $w/w_0$", ylim=(0, 3.2))
    b.text(0, 1.1, "elliptic: uniform", ha="center")
    b.text(0, 0.6, "rectangular wing\n(dashed)", ha="center", va="top", color=RED)
    for q in (a, b):
        q.set(xlabel=r"position along span $2y/b$", xlim=(-1.02, 1.02), xticks=[-1, 0, 1])
    save(fig)
