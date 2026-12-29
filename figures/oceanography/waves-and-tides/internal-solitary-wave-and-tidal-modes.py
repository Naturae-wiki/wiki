import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.8), constrained_layout=True)

# Left: solitary wave of depression from the numbers of the worked example
h1, h2, amp, L = 30.0, 120.0, 10.0, 138.6
x = np.linspace(-600, 600, 61)
z = -h1 - amp / np.cosh(x / L)**2
a.fill_between(x, z, 0, color=BLUE, alpha=0.12, lw=0)
a.fill_between(x, -(h1 + h2), z, color=BLUE, alpha=0.32, lw=0)
a.plot(x, z, color=BLUE)
a.axhline(0, color=INK, lw=1)
a.axhline(-(h1 + h2), color=OCHRE, lw=3)
a.annotate("", xy=(230, -15), xytext=(-170, -15), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8))
a.annotate("", xy=(-130, -95), xytext=(150, -95), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1))
a.text(-560, -19, "light", color=INK)
a.text(-560, -125, "dense", color=INK)
a.annotate("", xy=(560, 14), xytext=(250, 14), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
a.text(230, 14, "wave", ha="right", va="center")
a.set(xlim=(-600, 600), ylim=(-153, 26), xlabel="distance (m)", ylabel="height (m)")

# Right: frequency against wavenumber, first three modes, uniform N
N, H, f = 2.64e-3, 3700.0, 5.23e-5
w2 = 2 * np.pi / (12.42 * 3600)
k = np.linspace(0, 2 * np.pi / 40e3, 35)
for n, col in zip((1, 2, 3), (BLUE, GREEN, OCHRE)):
    m = n * np.pi / H
    w = np.sqrt((N**2 * k**2 + f**2 * m**2) / (k**2 + m**2))
    b.plot(k * 1e3 / (2 * np.pi) * 100, w * 1e4, color=col)
    k2 = m * np.sqrt((w2**2 - f**2) / (N**2 - w2**2))
    b.plot(k2 * 1e5 / (2 * np.pi), w2 * 1e4, "o", color=col, ms=5)
    ke = k[-1]
    b.text(ke * 1e5 / (2 * np.pi) + 0.04, w[-1] * 1e4, f"mode {n}", color=col, va="center")
    print(n, 2 * np.pi / k2 / 1e3)
b.axhline(w2 * 1e4, color=RED, ls="--", lw=1)
b.text(0.04, w2 * 1e4 + 0.1, "$M_2$ tide", color=RED)
b.axhline(f * 1e4, color=INK, ls=":", lw=1)
b.text(3.05, f * 1e4 - 0.27, "$f$ at 21°", ha="right")
b.set(xlim=(0, 3.1), ylim=(0, 5.2), xlabel="wavelengths per 100 km", ylabel=r"$\omega$ ($10^{-4}$ rad/s)")
save(fig)
