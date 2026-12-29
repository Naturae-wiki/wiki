"""Orifice plate with vena contracta, pressure along the pipe, reading error. Used by content/energy-engineering/fluid-machinery/flow-measurement.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

# lengths in pipe diameters; bore ratio 0.6; contraction coefficient 0.638
beta, Cc = 0.6, 0.62 + 0.38 * 0.6**6
rj = beta * np.sqrt(Cc) / 2
m = Cc * beta**2
fig, (a, p, e) = plt.subplots(3, 1, figsize=(6.6, 7.4), height_ratios=[1.35, 1.2, 1.3])

for s in (1, -1):
    a.plot([-1.5, 3], [0.5 * s, 0.5 * s], color=INK, lw=2.5)
    a.fill([-0.03, 0.03, 0.03, -0.03], np.array([beta / 2, beta / 2, 0.5, 0.5]) * s, color=INK)
    # edge of the main stream: approach, contraction, slow spreading
    x1 = np.linspace(-0.6, 0, 9)
    y1 = beta / 2 + (0.5 - beta / 2) * (x1 / 0.6) ** 2
    x2 = np.linspace(0, 0.5, 8)
    y2 = rj + (beta / 2 - rj) * (1 - x2 / 0.5) ** 2
    x3 = np.linspace(0.5, 2.6, 12)
    t = (x3 - 0.5) / 2.1
    y3 = rj + (0.5 - rj) * t**2 * (3 - 2 * t)
    a.plot(np.r_[x1, x2, x3], np.r_[y1, y2, y3] * s, color=BLUE, lw=1.5)
for y in (-0.12, 0.12):
    a.annotate("", xy=(-0.85, y), xytext=(-1.3, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5))
    a.annotate("", xy=(1.05, y * 0.7), xytext=(0.1, y * 0.7), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5))
a.plot([0.5, 0.5], [-rj, rj], color=RED, ls="--", lw=1.5)
a.text(0.5, 0.56, "vena contracta", color=RED, ha="center", fontsize=9)
a.text(0, 0.56, "plate", ha="right", fontsize=9)
a.text(0.75, 0.33, "eddies", fontsize=9)
a.set_aspect("equal")
a.axis("off")
a.set_xlim(-1.5, 3)
a.set_ylim(-0.56, 0.68)

# pressure change in units of the measured difference; end levels from the momentum balance
loss = (1 - m) / (1 + m)
x = np.r_[-1.5, -0.6, np.linspace(0, 0.5, 6), np.linspace(0.6, 2.6, 11), 3]
t = np.clip((x - 0.5) / 2.1, 0, 1)
y = np.where(x <= -0.6, 0.0, -1 + (1 - loss) * t**2 * (3 - 2 * t))
k = (x >= 0) & (x < 0.5)
y[k] = -0.75 - 0.25 * (1 - (1 - x[k] / 0.5) ** 2)
p.plot(x[:2], y[:2], color=INK)
p.plot([-0.6, -0.03], [0, 0.03], color=INK)
p.plot([-0.03, 0], [0.03, y[2]], color=INK, ls=":")
p.plot(x[2:], y[2:], color=INK)
p.plot([-0.6, 3], [0, 0], color=INK, lw=0.7, ls="--")
p.annotate("", xy=(0.5, -1), xytext=(0.5, 0), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4, shrinkA=0, shrinkB=0))
p.text(0.56, -0.38, "measured drop", color=RED, fontsize=9)
p.annotate("", xy=(2.75, -loss), xytext=(2.75, 0), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.4, shrinkA=0, shrinkB=0))
p.text(2.68, -0.33, f"lost: {loss:.2f}", color=BLUE, fontsize=9, ha="right")
p.set(xlim=(-1.5, 3), ylim=(-1.1, 0.15), xlabel="distance / diameter", ylabel="pressure change\n/ measured drop", xticks=[-1, 0, 1, 2, 3], yticks=[-1, 0])

r = np.linspace(0.1, 1, 30)
e.plot(100 * r, 0.25 / r**2, color=RED)
e.plot(100 * r, 0.5 / r, color=BLUE, ls="--")
e.text(29, 4.2, "orifice plate", color=RED, fontsize=9)
e.text(11, 1.0, "linear meter", color=BLUE, fontsize=9)
e.set(xlim=(10, 100), ylim=(0, 6), xlabel="flow rate (% of full scale)", ylabel="flow error (%)", xticks=[10, 50, 100], yticks=[0, 2, 4, 6])
for ax in (p, e):
    ax.yaxis.label.set_fontsize(9)
    ax.xaxis.label.set_fontsize(9)
fig.tight_layout()
save(fig)
