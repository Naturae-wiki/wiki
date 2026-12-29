import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g, rho = 9.81, 1025.0


def setup(L, U, h0=180.0, h1=5.0, n=4000):
    """Wind set-up along a shelf of width L sloping from h0 to h1 (total depth in the balance)."""
    tau = 1.2 * 2.5e-3 * U**2
    x = np.linspace(0, L, n + 1)
    h = h0 + (h1 - h0) * x / L
    e = np.zeros(n + 1)
    for i in range(n):
        e[i + 1] = e[i] + tau / (rho * g * (h[i] + e[i])) * L / n
    return x, e


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6), constrained_layout=True)
for L, col, lab in ((160e3, BLUE, "shelf 160 km wide"), (7e3, RED, "shelf 7 km wide")):
    x, e = setup(L, 40)
    i = np.unique(np.r_[np.arange(0, 3000, 200), np.arange(3000, 4001, 50)])
    a.plot((x[i] - L) / 1e3, e[i], color=col)
    U = np.linspace(0, 50, 26)
    b.plot(U, [setup(L, v, n=1500)[1][-1] for v in U], color=col, label=lab)
    print(L, e[-1])
a.set(xlabel="distance from the 5 m depth contour (km)", ylabel="wind set-up (m)", xlim=(-165, 4), ylim=(-0.05, 1.7))
a.text(-95, 0.42, "wide shelf", color=BLUE)
a.text(-9, 0.12, "narrow", color=RED, ha="right")
a.annotate("", xy=(-60, 1.35), xytext=(-140, 1.35), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
a.text(-100, 1.43, "wind 40 m/s", ha="center")
b.set(xlabel="wind speed (m/s)", ylabel="set-up at 5 m depth (m)", xlim=(0, 50), ylim=(-0.05, 2.6))
b.legend(frameon=False, loc="upper left")
save(fig)
