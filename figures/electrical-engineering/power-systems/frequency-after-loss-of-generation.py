import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

F0, D, K, DP, T, TS = 50.0, 0.6, 6.0, 1.0, 4.0, 120.0  # Hz, GW/Hz, GW/Hz, GW, s, s


def simulate(energy, tend, secondary=True, dt=0.01):
    """Loss of DP; returns t, frequency deviation, power change, secondary set-point."""
    m, x, p, q, out = 2 * energy / F0, 0.0, 0.0, 0.0, []
    for i in range(int(tend / dt) + 1):
        out.append((i * dt, x, p, q))
        dx, dp = (p - DP - D * x) / m, (-K * x + q - p) / T
        dq = -(K + D) / TS * x if secondary else 0.0
        x, p, q = x + dx * dt, p + dp * dt, q + dq * dt
    return np.array(out).T


fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6.2))
for energy, col, ls in ((150, BLUE, "-"), (75, RED, "--")):
    t, x, _, _ = simulate(energy, 30, False)
    a.plot(t[::50], F0 + x[::50], color=col, ls=ls, label=f"{energy} GJ stored")
a.axhline(F0 - DP / (K + D), color=INK, lw=0.8, ls=":")
a.text(29.8, 49.865, "49.85 Hz", ha="right", va="bottom", fontsize=10)
a.set(xlabel="time (s)", ylabel="frequency (Hz)", ylim=(49.55, 50.03), xlim=(0, 30),
      xticks=(0, 10, 20, 30), yticks=(49.6, 49.8, 50.0))
a.set_title("Primary only", loc="left")
a.legend(loc="lower right")
t, x, p, q = simulate(150, 600)
s = np.r_[0:3000:75, 3000:60001:3800]
b.plot(t[s] / 60, p[s], color=INK, label="total")
b.plot(t[s] / 60, q[s], color=BLUE, ls="--", label="secondary")
b.plot(t[s] / 60, -K * x[s], color=RED, ls="-.", label="primary")
b.set(xlabel="time (min)", ylabel="power (GW)", xlim=(0, 10), ylim=(-0.05, 2.0),
      xticks=(0, 5, 10), yticks=(0, 1, 2))
b.set_title("Primary and secondary, 150 GJ", loc="left")
b.legend(loc="upper right")
fig.tight_layout()
save(fig)
