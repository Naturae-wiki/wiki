import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

mc, xc = 2 / (3 * 3**0.5), 3**-0.5
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
for lo, hi, st in ((xc, 1.25, "-"), (-xc, xc, "--"), (-1.25, -xc, "-")):
    x = np.linspace(lo, hi, 60)
    a.plot(x - x**3, x, st, color=BLUE if st == "-" else INK, lw=2.2 if st == "-" else 1.3)
arrow(a, (mc, xc - 0.05), (0, -1.68), RED, 1.6)
arrow(a, (-mc, -xc + 0.05), (0, 1.68), RED, 1.6)
a.text(mc + 0.04, 0.0, "tips", color=RED)
a.text(-mc - 0.04, 0.0, "returns", color=RED, ha="right")
a.text(mc + 0.04, xc, r"$\mu_c$")
a.text(-mc - 0.04, -xc - 0.05, r"$-\mu_c$", ha="right", va="center")
a.set(xlabel=r"forcing $\mu$", ylabel="state $x$", xlim=(-0.75, 0.75), ylim=(-1.4, 1.4))
a.text(0.97, 0.97, "(a)", transform=a.transAxes, va="top", ha="right")


def run(dur, dt=0.01, end=40):
    x, xs = 1.0, []
    for i in range(int(end / dt)):
        if i % 25 == 0:
            xs.append((i * dt, x))
        m = 0.45 if 10 <= i * dt < 10 + dur else 0.0
        x += dt * (x - x**3 - m)
    return np.array(xs)


for dur, c, y in ((5, BLUE, 1.08), (8, RED, -0.88)):
    r = run(dur)
    print(dur, r[-1])
    b.plot(r[:, 0], r[:, 1], color=c)
    b.text(39, y, f"overshoot of {dur}", color=c, ha="right")
b.axhline(0, color=INK, lw=0.8, ls=":")
b.set(xlabel="time", ylabel="state $x$", ylim=(-1.4, 1.4), xlim=(0, 40))
b.text(0.02, 0.97, "(b)", transform=b.transAxes, va="top")
save(fig)
