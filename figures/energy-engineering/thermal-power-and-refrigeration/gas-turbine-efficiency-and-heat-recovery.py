"""Gas turbine efficiency against pressure ratio, and heat recovery diagram. Used by content/energy-engineering/thermal-power-and-refrigeration/gas-turbines-and-combined-cycles.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

k = 2 / 7


def eta(r, T3, eps=0.0, T1=300, e=0.88, d=0.04):
    T2 = T1 + T1 * (r**k - 1) / e
    T4 = T3 - e * T3 * (1 - (r * (1 - d)) ** -k)
    w = (T3 - T4) - (T2 - T1)
    q = T3 - T2 - eps * (T4 - T2)
    return 100 * w / q


fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 6.8))
r = np.geomspace(2, 50, 30)
for T3, ls in ((1300, ":"), (1600, "-"), (1900, "--")):
    y = eta(r, T3)
    a.plot(r, y, color=BLUE, ls=ls)
    a.text(51, y[-1], f"{T3} K", color=BLUE, fontsize=9, va="center")
rr = np.geomspace(2, 21.86, 22)
a.plot(rr, eta(rr, 1600, 0.8), color=RED)
a.text(8, 51, "with regenerator", color=RED, fontsize=9)
a.plot([20], [eta(20, 1600)], "o", color=INK)
a.set(xlim=(0, 57), ylim=(0, 58), xlabel="pressure ratio", ylabel="efficiency (%)", yticks=[0, 20, 40])

# single-pressure boiler, per kg of gas (kJ/kg); steam 6 MPa, 480 C
ms = 0.110906
Q = ms * np.array([0, 3375.21 - 2784.56, 3375.21 - 1213.73, 3375.21 - 199.38])
Tg = 524.1 - Q / 1.005
Ts = np.array([480, 275.6, 275.6, 47.6])
b.plot(Q, Tg, color=RED)
# superheat from the steam tables (temperature, enthalpy)
b.plot(ms * (3375.21 - np.array([3375.21, 3301.8, 3178.2, 3043.9, 2885.5, 2784.56])), [480, 450, 400, 350, 300, 275.6], color=BLUE, ls="--")
b.plot(Q[1:], Ts[1:], color=BLUE, ls="--")
b.annotate("", xy=(Q[2], 288), xytext=(Q[2] + 28, 400), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
b.text(Q[2] + 28, 405, "pinch, 10 K", ha="center", fontsize=9)
b.text(80, 465, "gas", color=RED, fontsize=9)
b.text(130, 245, "water boils at 6 MPa", color=BLUE, fontsize=9, ha="center")
b.text(Q[3] + 4, 174, "174", color=RED, fontsize=9, va="center")
b.text(270, 110, "water\nwarms", color=BLUE, fontsize=9, ha="center")
b.set(xlim=(0, 385), ylim=(0, 560), xlabel="heat from the gas (kJ/kg)", ylabel="temperature (°C)", xticks=[0, 100, 200, 300], yticks=[0, 200, 400])
fig.tight_layout()
save(fig)
