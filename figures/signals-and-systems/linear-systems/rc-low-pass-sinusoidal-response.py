"""Response of H(s) = 1/(1 + tau s), tau = 1 ms, to a 5 V sine at 2000 rad/s switched on at t = 0."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

tau, w, X = 1e-3, 2000.0, 5.0
H = 1 / (1 + 1j * w * tau)
t = np.linspace(0, 10e-3, 260)
x = X * np.sin(w * t)
steady = X * abs(H) * np.sin(w * t + np.angle(H))
y = steady - X * abs(H) * np.sin(np.angle(H)) * np.exp(-t / tau)

fig, ax = plt.subplots(figsize=(7, 3.7))
ms = t * 1e3
ax.axhline(0, color=INK, lw=0.7)
ax.plot(ms, x, color=BLUE, ls="--", lw=1.5, label="input $x$")
ax.plot(ms, steady, color=INK, ls=":", lw=1.6, label="steady part of $y$")
ax.plot(ms, y, color=RED, lw=2.2, label="output $y$")
n = 2
tx = (np.pi / 2 + 2 * np.pi * n) / w * 1e3
ty = tx - np.angle(H) / w * 1e3
ax.plot([tx, tx], [X, 6.0], color=INK, lw=0.8)
ax.plot([ty, ty], [X * abs(H), 6.0], color=INK, lw=0.8)
ax.annotate("", xy=(ty, 5.8), xytext=(tx, 5.8), arrowprops=dict(arrowstyle="<->", color=INK, lw=1, shrinkA=0, shrinkB=0))
ax.text(ty + 0.12, 5.8, "delay 0.55 ms", va="center", fontsize=10)
ax.set(xlabel="time (ms)", ylabel="voltage (V)", xlim=(0, 10), ylim=(-5.8, 6.6))
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=3, frameon=False)
fig.tight_layout()
save(fig)
