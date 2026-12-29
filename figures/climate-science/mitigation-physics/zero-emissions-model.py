import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

YR, F2, LAM, G = 3.15576e7, 3.71, 1.2, 0.7
C, CD = (1025 * 3990 * h * 0.71 / YR for h in (70, 1100))
f, tau = np.array([0.25, 0.35, 0.40]), np.array([1e12, 300.0, 20.0])


def go(constant, dt=0.05, end=300):
    """1000 PgC in 100 years, then zero emissions or constant composition: t, F, N, T."""
    q, T, D, out = np.zeros(3), 0.0, 0.0, []
    for i in range(int(end / dt) + 1):
        t = i * dt
        if not (constant and t > 100):
            ppm = q.sum() / 2.13
        F = F2 * np.log2(1 + ppm / 280)
        if i % 40 == 0:
            out.append((t, F, F - LAM * T, T, ppm))
        q = q + dt * (f * (10.0 if t < 100 else 0.0) - q / tau)
        T, D = T + dt * (F - LAM * T - G * (T - D)) / C, D + dt * G * (T - D) / CD
    return np.array(out)


z, k = go(False), go(True)
for t in (100, 150, 300):
    print(z[t // 2].round(2), k[t // 2].round(2))
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
a.plot(k[50:, 0], k[50:, 3], color=RED)
a.plot(z[:, 0], z[:, 3], color=BLUE)
a.axvline(100, color=INK, lw=0.8, ls=":")
a.text(298, 2.92, "constant composition", color=RED, ha="right")
a.text(298, 1.85, "zero emissions", color=BLUE, ha="right")
a.text(94, 0.15, "emissions", ha="right")
a.set(xlabel="year", ylabel="warming (K)", xlim=(0, 300), ylim=(0, 3.3))
a.text(0.02, 0.97, "(a)", transform=a.transAxes, va="top")
m = z[:, 0] >= 100
b.plot(z[m, 0], z[m, 1], color=RED)
b.plot(z[m, 0], z[m, 2], color=GREEN)
b.plot(z[m, 0], z[m, 1] - z[m, 2], color=BLUE, ls="--")
b.text(200, 3.25, "forcing $F$", color=RED)
b.text(200, 0.65, "heat uptake $N$", color=GREEN)
b.text(200, 2.15, "difference $F-N$", color=BLUE)
b.set(xlabel="year", ylabel=r"flux (W/m$^2$)", xlim=(100, 300), ylim=(0, 4.4))
b.text(0.97, 0.97, "(b)", transform=b.transAxes, va="top", ha="right")
save(fig)
