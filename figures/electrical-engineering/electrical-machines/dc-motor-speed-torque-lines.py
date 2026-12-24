"""Speed-torque lines and efficiency of a small permanent-magnet DC motor."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

R, K, TF = 0.50, 0.050, 0.010        # ohm, V s/rad, N m (friction torque)


def speed(T, V, R=R):
    return (V - R * (T + TF) / K) / K


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
for V, r, c, ls, lab in ((24, R, BLUE, "-", "24 V"), (12, R, RED, "--", "12 V"),
                         (24, 2.4, INK, ":", "24 V with 1.9 ohm in series")):
    stall = K * V / r - TF
    T = np.array([0, stall])
    a.plot(T, speed(T, V, r), color=c, ls=ls, label=lab)
a.plot(0.24, speed(0.24, 24), "o", color=BLUE)
a.annotate("example: 0.24 N m,\n430 rad/s", (0.24, 430), xytext=(0.62, 440), va="center",
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.set(xlabel="shaft torque (N m)", ylabel="speed (rad/s)", xlim=(0, 2.5), ylim=(0, 520))
a.legend(loc="upper right", bbox_to_anchor=(1, 0.8), frameon=False, fontsize=9)

I = np.geomspace(TF / K, 24 / R, 80)     # denser where the efficiency rises steeply
T = K * I - TF
w = speed(T, 24)
b.plot(T, T * w / (24 * I), color=RED, label="efficiency")
b.plot(T, T * w / 400, color=BLUE, ls="--", label="shaft power / 400 W")
b.set(xlabel="shaft torque (N m), supply 24 V", ylabel="efficiency, scaled power", xlim=(0, 2.5), ylim=(0, 1))
b.legend(loc="upper right", frameon=False, fontsize=9)
save(fig)
