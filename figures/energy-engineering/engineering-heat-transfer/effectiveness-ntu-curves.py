"""Effectiveness against NTU. Used by content/energy-engineering/engineering-heat-transfer/heat-exchangers.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save  # noqa: E402,F401


N = np.linspace(0, 5, 40)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
r = 0.625
X = np.exp(-N * (1 - r))
curves = [(1 - np.exp(-N), INK, ":", r"$C_r=0$, any arrangement"),
          ((1 - X) / (1 - r * X), BLUE, "-", r"counter, $C_r=0.625$"),
          (N / (1 + N), BLUE, "--", r"counter, $C_r=1$"),
          ((1 - np.exp(-N * (1 + r))) / (1 + r), RED, "-", r"parallel, $C_r=0.625$"),
          ((1 - np.exp(-2 * N)) / 2, RED, "--", r"parallel, $C_r=1$")]
for e, col, ls, name in curves:
    ax.plot(N, e, color=col, ls=ls)
    ax.text(5.08, e[-1], name, color=col, fontsize=8.5, va="center")
n0 = 3000 / 2090
x = np.exp(-n0 * (1 - r))
ax.plot([n0, n0], [(1 - x) / (1 - r * x), (1 - np.exp(-n0 * (1 + r))) / (1 + r)], "o", color=INK, ms=6, zorder=5)
ax.set(xlim=(0, 5), ylim=(0, 1.02), xlabel="NTU", ylabel=r"effectiveness $\varepsilon$")
save(fig)
