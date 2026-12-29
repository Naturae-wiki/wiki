"""Torque and stator current against speed for a 400 V, 50 Hz, four-pole induction motor."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

V, R1, X1, X2, XM = 400 / 3**0.5, 0.6, 1.2, 1.2, 40
WS = 2 * np.pi * 50 / 2


def motor(s, R2):
    z2 = R2 / s + 1j * X2
    zm = 1j * XM * z2 / (1j * XM + z2)
    i1 = V / (R1 + 1j * X1 + zm)
    return 3 * abs(i1 * zm / z2)**2 * R2 / s / WS, abs(i1)


s = np.concatenate([np.linspace(1, 0.3, 15), np.linspace(0.29, 1e-6, 28)])
n = 1500 * (1 - s)
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4), layout="constrained")
for ax, k, y in ((a, 0, 52.87), (b, 1, 14.32)):
    q, r = motor(s, 0.5)[k], motor(s, 1.0)[k]
    ax.plot(n, q, color=BLUE, label="normal")
    ax.plot(n, r, color=RED, ls="--", label="rotor resistance doubled")
    ax.plot(n, q / 3, color=INK, ls=":", label="star connection for starting")
    ax.plot(1455, y, "o", color=BLUE)
    ax.set(xlabel="speed (rev/min)", xlim=(0, 1520), xticks=range(0, 1501, 500))
a.set(ylabel="torque (N m)", ylim=(0, 225), yticks=range(0, 201, 50))
b.set(ylabel="line current (A)", ylim=(0, 100), yticks=range(0, 101, 25))
a.legend(loc="upper left", frameon=False, fontsize=9)
save(fig)
