"""Lag of 10 s with a dead time of 5 s: PI against Smith predictor, and feedforward from a measured disturbance."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

DT = 0.02


def sim(T, Kp, smith=False, r=1.0, load=None, dist=0.0, ff=0.0, L=5.0, tau=10.0, Ti=10.0):
    """PI on e^{-Ls}/(tau s + 1). load: time of a load of -1 at the plant input.
    dist: size of a disturbance starting at t = 5 s, reaching the output through e^{-2s}/(tau s + 1)."""
    n, nl = int(T / DT), int(round(L / DT))
    x = xm = xd = integ = 0.0
    U, M, Y = np.zeros(n), np.zeros(n), np.zeros(n)
    for k in range(n):
        t = k * DT
        Y[k], M[k] = x + xd, xm
        e = r - Y[k]
        if smith:
            e -= xm - (M[k - nl] if k >= nl else 0)
        U[k] = Kp * (e + integ / Ti) + (ff if t >= 5 else 0)
        integ += DT * e
        q = (U[k - nl] if k >= nl else 0) - (1 if load is not None and t >= load + L else 0)
        x += DT * (q - x) / tau
        xm += DT * (U[k] - xm) / tau
        xd += DT * ((dist if t >= 7 else 0) - xd) / tau
    return np.arange(n) * DT, Y


KP = 10 * np.pi / 30
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8))
for kp, sm, c, ls, lab in ((KP, False, BLUE, "--", "PI"), (4, True, RED, "-", "Smith")):
    t, y = sim(120, kp, sm, load=60)
    a.plot(t[::50], y[::50], color=c, ls=ls, label=lab)
a.axhline(1, color=INK, lw=0.7)
a.axvspan(0, 5, color=INK, alpha=0.12, lw=0)
a.axvspan(60, 70, color=INK, alpha=0.12, lw=0)
a.text(11, 0.08, "dead time")
a.text(71, 0.08, "no correction can\narrive before 70 s")
a.set(xlabel="$t$ (s)", ylabel="output $y$", xlim=(0, 120), ylim=(0, 1.45))
a.set_xticks([0, 60, 120])
a.set_yticks([0, 0.5, 1])
a.legend(loc="upper center", ncol=2)
for ff, c, ls, lab in ((0, BLUE, "--", "feedback only"), (-0.5, RED, "-", "feedback and feedforward")):
    t, y = sim(60, KP, r=0.0, dist=0.5, ff=ff)
    b.plot(t[::50], y[::50], color=c, ls=ls, label=lab)
b.axhline(0, color=INK, lw=0.7)
b.set(xlabel="$t$ (s)", ylabel="output $y$", xlim=(0, 60), ylim=(-0.08, 0.32))
b.set_xticks([0, 20, 40, 60])
b.set_yticks([0, 0.1, 0.2])
b.legend(loc="upper right")
fig.tight_layout()
save(fig)
