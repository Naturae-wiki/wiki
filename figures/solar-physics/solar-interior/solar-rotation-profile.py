"""Rotation rate inside the Sun as a smooth model, for
solar-physics/solar-interior/differential-rotation-and-the-tachocline.

Surface: A + B sin^2 + C sin^4 through periods of 25.67, 28 and 36 days at latitudes 0, 40 and 80 degrees.
It rises by 5% down to 0.96 R, stays constant with depth to the tachocline (centre 0.70 R, an
error-function step) and joins a rigid interior at 430 nHz. A model built from the numbers quoted on
the page, not a helioseismic inversion.
"""
import sys
from math import erf
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, RED, BLUE, GREEN, INK, save

lat, per = np.radians([0, 40, 80]), np.array([25.67, 28, 36])
s = np.sin(lat) ** 2
C = np.linalg.solve(np.array([s ** 0, s, s ** 2]).T, 1e9 / (per * 86400))
print("A, B, C (nHz):", C)


def omega(x, la):
    u = np.sin(la) ** 2
    top = (C[0] + C[1] * u + C[2] * u ** 2) * (1 + 0.05 * np.clip((1 - x) / 0.04, 0, 1))
    step = 0.5 * (1 + np.vectorize(erf)((x - 0.70) / 0.02))
    return 430 + step * (top - 430)


fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2), gridspec_kw=dict(width_ratios=[1, 1.15]))
x, la = np.meshgrid(np.r_[0.5:0.66:3j, 0.67:0.74:12j, 0.78:0.94:3j, 0.96:1:5j], np.linspace(0, np.pi / 2, 31))
cs = a.contour(x * np.cos(la), x * np.sin(la), omega(x, la), levels=[340, 370, 400, 420, 440, 460], colors=INK,
               linewidths=1.3)
t = np.linspace(0, np.pi / 2, 40)
a.plot(np.cos(t), np.sin(t), color=INK, lw=2)
a.fill(np.r_[0.68 * np.cos(t), 0.73 * np.cos(t[::-1])], np.r_[0.68 * np.sin(t), 0.73 * np.sin(t[::-1])],
       color="#ecd9d4", lw=0, zorder=0)
a.fill(np.r_[0, 0.68 * np.cos(t)], np.r_[0, 0.68 * np.sin(t)], color="#f0e3cc", lw=0, zorder=0)
grid = np.linspace(0, np.pi / 2, 901)
for lv in (340, 400, 460):
    deg = np.degrees(grid[np.argmin(abs(omega(0.85, grid) - lv))])
    a.text(0.85 * np.cos(np.radians(deg)), 0.85 * np.sin(np.radians(deg)), lv, ha="center", va="center",
           bbox=dict(fc="white", ec="none", pad=1), fontsize=11)
a.text(0.3, 0.3, "rigid,\n430 nHz", ha="center", va="center")
a.annotate("tachocline", (0.705 * np.cos(0.1), 0.0705), (0.60, -0.17), arrowprops=dict(arrowstyle="-", color=RED),
           color=RED, ha="center")
a.text(0.02, 1.05, "pole", ha="left")
a.text(1.03, 0.0, "equator", ha="left")
a.set(xlim=(0, 1.25), ylim=(-0.2, 1.12), aspect="equal")
a.axis("off")

r = np.r_[0.5, np.linspace(0.65, 0.75, 21), 0.96, 1]
b.axvspan(0.68, 0.73, color="#ecd9d4", lw=0)
for deg, c, ls in ((0, RED, "-"), (30, GREEN, "--"), (60, BLUE, "-.")):
    y = omega(r, np.radians(deg))
    b.plot(r, y, ls, color=c)
    b.text(0.84, y[-2] + 5, f"{deg}°", color=c, va="bottom")
b.set(xlim=(0.5, 1.0), ylim=(340, 500), xlabel="r / R", ylabel="rotation rate (nHz)", xticks=[0.5, 0.7, 0.9],
      yticks=[350, 400, 450, 500])
fig.tight_layout(w_pad=1)
save(fig)
