"""Level of a tank with a square-root outflow: nonlinear model against its linearisation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

A, q0, h0 = 2.0, 0.010, 1.0          # m^2, m^3/s, m
c = q0 / h0**0.5
K, tau = 2 * h0 / q0, 2 * A * h0 / q0

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.0), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.28))
h = 2.4 * np.linspace(0, 1, 40)**2
a.plot(h, 1e3 * c * np.sqrt(h), color=INK)
hl = np.array([0.0, 2.4])
a.plot(hl, 1e3 * (q0 + (hl - h0) / K), color=RED, ls="--")
a.plot([h0], [1e3 * q0], "o", color=INK)
a.annotate("operating\npoint", (h0, 10), (1.25, 5.6), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.text(1.72, 11.9, "exact", va="top")
a.text(1.45, 14.0, "tangent", color=RED, ha="right")
a.set(xlabel="level $h$ (m)", ylabel="outflow (L/s)", xlim=(0, 2.4), ylim=(0, 18))

t = np.linspace(0, 2400, 2401)
for f, name in ((1.5, "+50%"), (1.1, "+10%"), (0.5, "\u221250%")):
    y = np.empty_like(t); y[0] = h0
    F = lambda v: (f * q0 - c * np.sqrt(max(v, 0))) / A
    for i in range(len(t) - 1):
        k1 = F(y[i]); k2 = F(y[i] + k1 / 2); k3 = F(y[i] + k2 / 2); k4 = F(y[i] + k3)
        y[i + 1] = y[i] + (k1 + 2 * k2 + 2 * k3 + k4) / 6
    lin = h0 + K * (f - 1) * q0 * (1 - np.exp(-t / tau))
    b.plot(t[::60] / 60, y[::60], color=INK)
    b.plot(t[::60] / 60, lin[::60], color=RED, ls="--")
    b.text(40.6, (y[-1] + lin[-1]) / 2, name, va="center")
    print(name, "exact end", f**2 * h0, "at 40 min", y[-1], "lin", lin[-1], "63% time", t[np.argmax(abs(y - h0) >= 0.632 * abs(f**2 - 1))])
b.plot([], [], color=INK, label="exact")
b.plot([], [], color=RED, ls="--", label="linearised")
b.legend(loc="upper left", bbox_to_anchor=(0.0, 1.12), ncol=2)
b.set(xlabel="time after the step in inflow (min)", ylabel="level $h$ (m)", xlim=(0, 40), ylim=(0, 2.4))
a.set_xticks([0, 1, 2]); a.set_yticks([0, 5, 10, 15]); b.set_yticks([0, 1, 2])
save(fig)
