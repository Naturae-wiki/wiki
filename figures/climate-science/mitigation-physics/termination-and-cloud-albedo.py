import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

YR, LAM, G = 3.15576e7, 1.2, 0.7
C, CD = (1025 * 3990 * h * 0.71 / YR for h in (70, 1100))


def go(srm, dt=0.05, end=150):
    """Forcing of 3.71 W/m2 per century; SRM holds the total at its year-30 value until year 100."""
    T = D = 0.0
    out = []
    for i in range(int(end / dt) + 1):
        t = i * dt
        if i % 20 == 0:
            out.append((t, T))
        F = 0.0371 * (30 if srm and 30 <= t < 100 else t)
        T, D = T + dt * (F - LAM * T - G * (T - D)) / C, D + dt * G * (T - D) / CD
    return np.array(out)


n, s = go(False), go(True)
print(n[[100, 105]], s[[100, 105]])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
a.plot(n[:, 0], n[:, 1], color=RED)
a.plot(s[:, 0], s[:, 1], color=BLUE)
a.text(88, 2.05, "without SRM", color=RED, ha="right")
a.text(65, 0.42, "with SRM", color=BLUE, ha="center")
a.text(105, 0.95, "SRM stops", color=INK)
a.set(xlabel="year", ylabel="warming (K)", xlim=(0, 150), ylim=(0, 3.5))
a.text(0.02, 0.97, "(a)", transform=a.transAxes, va="top")
r = np.linspace(1, 5, 60)
for A0, c in ((0.8, OCHRE), (0.5, BLUE), (0.2, GREEN)):
    q = A0 / (1 - A0) * r ** (1 / 3)
    b.plot(r, q / (1 + q), color=c)
    b.axhline(A0, color=c, lw=0.8, ls=":")
    b.text(4.95, A0 - 0.055, f"initial {A0}", color=c, ha="right")
b.set(xlabel="number of droplets / initial number", ylabel="cloud albedo", xlim=(1, 5), ylim=(0, 1))
b.text(0.02, 0.97, "(b)", transform=b.transAxes, va="top")
save(fig)
