import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

L, V, A = np.pi / 2, 2.0, 8.0  # rad, rad/s, rad/s^2

def cubic():
    T = max(1.5 * L / V, np.sqrt(6 * L / A))
    x = np.linspace(0, 1, 31)
    return T * x, L * (3*x**2 - 2*x**3), L / T * 6 * (x - x**2), L / T**2 * (6 - 12*x)

def quintic():
    T = max(1.875 * L / V, np.sqrt(10 / np.sqrt(3) * L / A))
    x = np.linspace(0, 1, 35)
    return (T * x, L * (10*x**3 - 15*x**4 + 6*x**5),
            L / T * 30 * (x**2 - 2*x**3 + x**4), L / T**2 * (60*x - 180*x**2 + 120*x**3))

def trapezium():
    ta = V / A
    T = L / V + ta
    t = np.concatenate([np.linspace(0, ta, 10), np.linspace(ta, T - ta, 2), np.linspace(T - ta, T, 10)])
    a = np.concatenate([np.full(10, A), np.zeros(2), np.full(10, -A)])
    v = np.minimum(np.minimum(A * t, V), A * (T - t))
    s = np.where(t <= ta, A*t**2/2, np.where(t <= T - ta, V*(t - ta/2), L - A*(T - t)**2/2))
    return t, s, v, a

fig, ax = plt.subplots(3, 1, figsize=(7, 7.4), sharex=True)
for f, c, ls, lab in ((trapezium, INK, "-", "trapezoidal"), (cubic, BLUE, "--", "cubic"),
                      (quintic, RED, "-.", "minimum jerk")):
    t, s, v, a = f()
    ax[0].plot(t, s, color=c, ls=ls, label=lab)
    ax[1].plot(t, v, color=c, ls=ls)
    # include the jumps from and to rest
    ax[2].plot(np.r_[0, t, t[-1]], np.r_[0, a, 0], color=c, ls=ls)
for y in (V,):
    ax[1].axhline(y, color=INK, lw=0.8, ls=":")
for y in (A, -A):
    ax[2].axhline(y, color=INK, lw=0.8, ls=":")
ax[1].text(1.5, V + 0.06, "limit", ha="right"); ax[2].text(1.5, A + 0.4, "limit", ha="right")
ax[1].set_ylim(0, 2.4); ax[2].set_ylim(-10, 10.8)
ax[0].set_ylabel("angle (rad)"); ax[1].set_ylabel("speed (rad/s)")
ax[2].set_ylabel("acceleration (rad/s²)"); ax[2].set_xlabel("time (s)")
ax[0].legend(loc="lower right", frameon=False)
fig.tight_layout()
save(fig)
