"""P, PI and PID control of 1/(s+1)^3, and integral windup under actuator saturation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save


def simulate(Kp, Ti, Td, T, load=None, umax=np.inf, clamp=False, N=10, h=0.001):
    """Setpoint step at t = 0; load step of 1 at the plant input at t = load."""
    n = int(round(T / h))
    x, I, yf = np.zeros(3), 0.0, 0.0
    t, Y, U, V = np.arange(n) * h, np.zeros(n), np.zeros(n), np.zeros(n)
    for k in range(n):
        y = x[2]
        e = 1 - y
        d = 0.0
        if Td:                      # derivative of the measurement, filtered
            r = N / Td
            d = -Kp * Td * r * (y - yf)
            yf += h * r * (y - yf)
        v = Kp * e + I + d
        u = min(max(v, -umax), umax)
        if Ti and not (clamp and u != v and e * v > 0):
            I += h * Kp / Ti * e
        q = u + (1 if load is not None and t[k] >= load else 0)
        x = x + h * np.array([q - x[0], x[0] - x[1], x[1] - x[2]])
        Y[k], U[k], V[k] = y, u, v
    return t, Y, U, V


KU, TU = 8, 2 * np.pi / 3 ** 0.5
RUNS = {"P": (0.5 * KU, 0, 0), "PI": (0.45 * KU, TU / 1.2, 0), "PID": (0.6 * KU, TU / 2, TU / 8)}

if __name__ == "__main__":
    fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6))
    for (name, p), c, ls in zip(RUNS.items(), (INK, BLUE, RED), (":", "--", "-")):
        t, y, *_ = simulate(*p, 50, load=25)
        a.plot(t[::250], y[::250], color=c, ls=ls, label=name)
    for clamp, c, ls, lab in ((False, RED, "-", "integrator always on"), (True, BLUE, "--", "integrator stopped at the limit")):
        t, y, *_ = simulate(*RUNS["PID"], 25, umax=1.2, clamp=clamp)
        b.plot(t[::400], y[::400], color=c, ls=ls, label=lab)
    for ax in (a, b):
        ax.axhline(1, color=INK, lw=0.7)
        ax.set_xlabel("$t$ (s)")
        ax.set_ylabel("output $y$")
        ax.margins(x=0)
    a.set_ylim(0, 2.1)
    b.set_ylim(0, 1.8)
    a.annotate("load step", (25, 1.05), (25, 1.6), ha="center", arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
    a.legend(loc="upper right", ncol=3, frameon=False)
    b.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    save(fig)
