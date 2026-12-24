import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save


# Car speed: (20 s + 1)(0.5 s + 1)^2 + L0 = 0 is the characteristic equation.
M, DRAG, LAG, HILL = 1200.0, 60.0, 0.5, -1200 * 9.81 * 0.03


def hill_response(loop_gain, t_end, n=20000):
    """Speed change after the hill starts, with two actuator lags of LAG seconds (RK4)."""
    kp, h = loop_gain * DRAG, t_end / n
    a = np.array([[-DRAG / M, 1 / M, 0], [0, -1 / LAG, 1 / LAG], [-kp / LAG, 0, -1 / LAG]])
    b = np.array([HILL / M, 0, 0])
    x, out = np.zeros(3), [0.0]
    for _ in range(n):
        k1 = a @ x + b
        k2 = a @ (x + h / 2 * k1) + b
        k3 = a @ (x + h / 2 * k2) + b
        k4 = a @ (x + h * k3) + b
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x[0])
    return np.linspace(0, t_end, n + 1)[::100], np.array(out)[::100]


if __name__ == "__main__":
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 5.6), constrained_layout=True)
    t, v = hill_response(0, 80, n=10000)
    a1.plot(t, v, color=RED, ls="--")
    a1.text(40, -4.6, "no feedback", color=RED)
    t, v = hill_response(10, 80, n=10000)
    a1.plot(t, v, color=BLUE)
    a1.text(40, -1.3, "$L_0 = 10$", color=BLUE)
    a1.set_ylim(-6.5, 0.4)
    for gain, col, ls in [(10, BLUE, "-"), (40, INK, "--"), (100, RED, ":")]:
        t, v = hill_response(gain, 20)
        a2.plot(t, v, color=col, ls=ls, label=f"$L_0 = {gain}$")
    a2.legend(loc="lower left", ncol=3, frameon=False)
    a2.set_ylim(-1.3, 0.7)
    for ax in (a1, a2):
        ax.axhline(0, color=INK, lw=0.6)
        ax.set_xlabel("time (s)")
        ax.set_ylabel("speed change (m/s)")
    save(fig)
