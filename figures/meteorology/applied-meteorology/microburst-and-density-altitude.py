"""Left: airspeed of an aircraft with constant ground speed 70 m/s crossing a model microburst; the outflow is
u = U (x/R) exp[(1 - x^2/R^2)/2] with U = 15 m/s and R = 1 km. Right: density altitude against temperature for airports at
three elevations with standard pressure (International Standard Atmosphere)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig = plt.figure(figsize=(9.4, 4.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1], height_ratios=[.8, 1], wspace=.28, hspace=.08)
s, a, b = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])

s.plot([-3, 3], [0, 0], color=INK, lw=1.5)
for x0 in (-.35, .35):
    arrow(s, (x0, 1.0), (0, -.72), BLUE, 2.2)
for d in (-1, 1):
    arrow(s, (d * .6, .16), (d * 1.2, 0), BLUE, 2.2)
s.plot([-3, 2.6], [.78, .22], color=RED, lw=1.4, ls="--")
arrow(s, (2.4, .24), (.35, -.035), RED, 1.4)
s.text(-2.95, .9, "flight path", fontsize=10)
s.text(-1.2, -.06, "headwind", ha="center", va="top", fontsize=10)
s.text(1.2, -.06, "tailwind", ha="center", va="top", fontsize=10)
s.set_xlim(-3, 3)
s.set_ylim(-.3, 1.08)
s.axis("off")

x = np.linspace(-3, 3, 61)
a.plot(x, 70 - 15 * x * np.exp((1 - x ** 2) / 2), color=RED)
a.axhline(70, color=INK, lw=1, ls=":")
a.set_xlim(-3, 3)
a.set_ylim(50, 90)
a.set_xticks([-2, 0, 2])
a.set_yticks([55, 70, 85])
a.set_xlabel("distance from centre (km)")
a.set_ylabel("airspeed (m/s)")

G, n = .0065, 9.80665 * .028964 / (.0065 * 8.3144598)
T = np.array([-10, 0, 10, 20, 30, 40])
for z, ls, c in ((0, "-", INK), (1000, "--", BLUE), (2000, "-.", RED)):
    p = (1 - G * z / 288.15) ** n
    da = 288.15 / G * (1 - (p / ((T + 273.15) / 288.15)) ** (1 / (n - 1)))
    b.plot(T, da / 1e3, color=c, ls=ls)
    b.plot(15 - G * z, z / 1e3, "o", color=c, ms=6)
    b.text(41, da[-1] / 1e3, f"{z} m", va="center", fontsize=10)
b.set_xlim(-10, 40)
b.set_ylim(-1, 4)
b.set_xticks([-10, 0, 20, 40])
b.set_yticks([0, 2, 4])
b.set_xlabel("air temperature (°C)")
b.set_ylabel("density altitude (km)")
save(fig)
