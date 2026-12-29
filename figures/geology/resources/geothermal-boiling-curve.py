"""Left: sketch of a hydrothermal system above an intrusion. Right: boiling temperature of water against depth and two ground temperature profiles."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.4), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.22, left=0.01, right=0.98, top=0.95, bottom=0.14))
ax.set(xlim=(0, 10), ylim=(0, 7), xticks=[], yticks=[])
ax.grid(False)
for s in ax.spines.values():
    s.set_visible(False)
sx, sy = [0, 1.5, 3, 4.6, 6.5, 8.2, 10], [6.3, 6.1, 5.7, 5.4, 5.6, 6.0, 6.25]
ax.fill(sx + [10, 0], sy + [0, 0], color="#e4dfd2", lw=0)
ax.fill([1.9, 3.2, 6.6, 8.3, 6.9, 3.0], [4.1, 4.4, 4.4, 4.1, 4.85, 4.85], color="#aaa59b", lw=0)
ax.fill([1.6, 2.2, 3.4, 5.2, 6.8, 7.8, 8.3], [0, 0.8, 1.35, 1.5, 1.25, 0.7, 0], facecolor="#d98a72", edgecolor=INK, lw=1)
ax.plot(sx, sy, color=INK, lw=1.4)
ax.plot([5.1, 4.55], [1.5, 5.4], color=INK, lw=1.8)
ax.text(5, 0.45, "hot intrusion", ha="center", fontsize=10.5)
ax.text(6.0, 4.62, "clay cap", ha="center", va="center", fontsize=10)
for a in ([(0.9, 5.9), (0.9, 2.6)], [(1.1, 2.1), (3.2, 1.75)], [(9.2, 5.9), (9.2, 2.6)], [(9.0, 2.1), (7.0, 1.7)]):
    arrow(ax, a[0], (a[1][0] - a[0][0], a[1][1] - a[0][1]), BLUE, 2)
for a in ([(4.4, 1.9), (3.95, 4.2)], [(5.75, 1.9), (5.25, 4.2)]):
    arrow(ax, a[0], (a[1][0] - a[0][0], a[1][1] - a[0][1]), RED, 2)
ax.text(1.15, 3.2, "cold water\nsinks", fontsize=10, va="center")
ax.text(5.95, 3.1, "hot water\nrises", fontsize=10, va="center")
ax.text(1.5, 6.55, "rain", fontsize=10)
ax.text(4.6, 5.75, "hot spring", ha="center", fontsize=10)

# boiling curve: a column of water at its boiling point at every depth
def Tsat(p):  # K, inverse of the IAPWS-IF97 saturation equation, p in Pa
    n = [1167.0521452767, -724213.16703206, -17.073846940092, 12020.82470247, -3232555.0322333, 14.91510861353, -4823.2657361591, 405113.40542057, -0.23855557567849, 650.17534844798]
    b = (p / 1e6) ** 0.25
    E, F, G = b * b + n[2] * b + n[5], n[0] * b * b + n[3] * b + n[6], n[1] * b * b + n[4] * b + n[7]
    D = 2 * G / (-F - np.sqrt(F * F - 4 * E * G))
    return (n[9] + D - np.sqrt((n[9] + D) ** 2 - 4 * (n[8] + n[9] * D))) / 2


def rho(T):  # saturated liquid, Wagner and Pruss, kg/m3
    t = 1 - T / 647.096
    return 322 * (1 + 1.99274064 * t ** (1 / 3) + 1.09965342 * t ** (2 / 3) - 0.510839303 * t ** (5 / 3) - 1.75493479 * t ** (16 / 3) - 45.5170352 * t ** (43 / 3) - 6.74694450e5 * t ** (110 / 3))


p, z, zs, Ts = 101325.0, 0.0, [], []
while z <= 2000:
    zs.append(z), Ts.append(Tsat(p) - 273.15)
    p += rho(Tsat(p)) * 9.81 * 5
    z += 5
zs, Ts = np.array(zs), np.array(Ts)
print([(d, round(float(np.interp(d, zs, Ts)), 1)) for d in (0, 10, 20, 100, 500, 1000, 2000)])
k = [0, 1, 2, 4, 7, 12, 20, 32, 50, 80, 120, 170, 230, 300, 400]
bx.plot(Ts[k], zs[k] / 1000, color=RED, lw=2.2)
bx.fill_betweenx(zs[k] / 1000, Ts[k], 380, color=RED, alpha=0.1, lw=0)
bx.plot([10, 60], [0, 2], color=INK, lw=1.8, ls="--")
h = np.array([0, 0.1, 0.3, 0.45, 0.6, 1.3, 2.0])
bx.plot([30, 95, 185, 225, 240, 250, 255], h, color=BLUE, lw=1.8, ls="-.")
bx.set(xlim=(0, 380), ylim=(2, 0), xlabel="temperature (°C)", ylabel="depth (km)", xticks=[0, 100, 200, 300], yticks=[0, 0.5, 1, 1.5, 2])
bx.text(300, 0.35, "steam", fontsize=11, ha="center")
bx.text(318, 1.05, "boiling curve", fontsize=10, rotation=-68, ha="center", va="center", color=RED)
bx.text(60, 1.0, "25 °C/km", fontsize=10)
bx.text(232, 1.55, "geothermal\nfield", fontsize=10, ha="right", color=BLUE)
save(fig)

# no indentation inside the outlines: keeps the file small
svg = Path(__file__).with_suffix(".svg")
svg.write_text(re.sub(r"\n\s*(?=[LMQz<])", "\n", svg.read_text()))
