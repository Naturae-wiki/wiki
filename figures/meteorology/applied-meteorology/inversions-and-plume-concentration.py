"""Left: idealised temperature profiles at night (inversion at the ground) and by day (mixing layer under an inversion aloft).
Right: ground-level concentration under the plume axis from the Gaussian formula, Q = 100 g/s, u = 5 m/s, H = 100 m,
dispersion coefficients of the Wikipedia article "Atmospheric dispersion modeling" for classes B, D and F."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.3), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.28))
G = 9.8e-3
# residual layer: same potential temperature above the night inversion; free air 6 K/km above 1100 m
T0 = 20
day = [(0, T0), (1000, T0 - G * 1000), (1100, T0 - G * 1000 + 3), (1500, T0 - G * 1000 + 3 - 2.4)]
night = [(0, 11), (150, T0 - G * 150)] + day[1:]
z, T = np.array(night).T
a.plot(T, z, color=BLUE, ls="--", label="night")
z, T = np.array(day).T
a.plot(T, z, color=RED, label="day")
a.text(14.6, 1040, "inversion aloft", fontsize=10, va="center")
a.text(3.6, 70, "ground\ninversion", fontsize=10, va="center")
a.set_xlim(3, 24)
a.set_ylim(0, 1500)
a.set_xticks([5, 10, 15, 20])
a.set_yticks([0, 500, 1000, 1500])
a.set_xlabel("temperature (°C)")
a.set_ylabel("height (m)")
a.legend(fontsize=10, loc="upper right")

K = dict(B=(-1.634, 1.0350, -.0096, -1.999, .8752, .0136), D=(-2.555, 1.0423, -.0087, -3.186, 1.1737, -.0316),
         F=(-3.143, 1.0148, -.0070, -4.490, 1.4024, -.0540))
x = np.geomspace(200, 4e4, 61)
l = np.log(x)
for c, col, ls, xy in (("B", RED, "-", (.95, 300)), ("D", INK, "--", (4.3, 160)), ("F", BLUE, ":", (18, 72))):
    p, q, r, s, t, w = K[c]
    sy, sz = np.exp(p + q * l + r * l * l), np.exp(s + t * l + w * l * l)
    b.plot(x / 1e3, 100 / (np.pi * 5 * sy * sz) * np.exp(-100 ** 2 / 2 / sz ** 2) * 1e6, color=col, ls=ls)
    b.text(*xy, c, fontsize=12, color=col)
b.set_xscale("log")
b.set_xticks([.2, 1, 5, 20], ["0.2", "1", "5", "20"])
b.minorticks_off()
b.set_xlim(.2, 40)
b.set_ylim(0, 340)
b.set_yticks([0, 100, 200, 300])
b.set_xlabel("distance downwind (km)")
b.set_ylabel("concentration (µg/m³)")
save(fig)
