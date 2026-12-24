"""Temperatures along a parallel-flow and a counter-flow exchanger with the same UA. Used by content/energy-engineering/engineering-heat-transfer/heat-exchangers.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save  # noqa: E402,F401


UA, Ch, Cc, Th, Tc = 3000.0, 2090.0, 3344.0, 80.0, 20.0
s = np.linspace(0, 1, 30)
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True)
# parallel flow: the difference decays with (1/Ch + 1/Cc)
k = UA * (1 / Ch + 1 / Cc)
q = 60 * (1 - np.exp(-k * s)) * UA / k
hot_p, cold_p = Th - q / Ch, Tc + q / Cc
# counter flow: x runs with the hot fluid, the difference decays with (1/Ch - 1/Cc)
k = UA * (1 / Ch - 1 / Cc)
r = Ch / Cc
X = np.exp(-k)
eff = (1 - X) / (1 - r * X)
d1 = 60 * (1 - r * eff)
q = d1 * (1 - np.exp(-k * s)) * UA / k
hot_c, cold_c = Th - q / Ch, Tc + (q[-1] - q) / Cc
for ax, h, c, title, sgn in [(axes[0], hot_p, cold_p, "parallel flow", 1), (axes[1], hot_c, cold_c, "counter flow", -1)]:
    ax.plot(s, h, color=RED)
    ax.plot(s, c, color=BLUE, ls="--")
    for y, col, d in [(h, RED, 1), (c, BLUE, sgn)]:
        i, j = (13, 16) if d == 1 else (16, 13)
        ax.annotate("", (s[j], y[j]), (s[i], y[i]), arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
    ax.text(0.5, h[15] + 5, "hot", color=RED, ha="center")
    ax.text(0.5, c[15] - 9, "cold", color=BLUE, ha="center")
    for x, y, ha, up in [(0, h[0], "left", 3), (1, h[-1], "right", 3), (0, c[0], "left", -7), (1, c[-1], "right", -7)]:
        ax.text(x, y + up + (3 if x and up > 0 else 0), f"{y:.1f}", ha=ha, fontsize=8.5)
    ax.set(title=title, xlabel="fraction of area from hot inlet", xlim=(-0.03, 1.03), ylim=(8, 90))
axes[0].set_ylabel(r"temperature ($^\circ$C)")
save(fig)
