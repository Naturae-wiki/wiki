"""Lines of position with a common clock error, and relativistic clock rates against orbit radius."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 9.6), gridspec_kw=dict(height_ratios=[1.25, 1]))
L, bias = 800, 300
for i, deg in enumerate((90, 30, 150)):
    u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    p = np.array([-u[1], u[0]])
    for off, st, col, lw in ((0, "-", INK, 1.3), (-bias, "--", RED, 2)):
        q = np.array([off * u - 1500 * p, off * u + 1500 * p])
        a.plot(q[:, 0], q[:, 1], st, color=col, lw=lw)
    arrow(a, 170 * u, 240 * u, color=BLUE)
    a.text((0, 640, -640)[i], (430, 200, 200)[i], f"satellite {i + 1}", color=BLUE, ha="center", va="bottom")
a.plot(0, 0, "o", color=INK, ms=9)
a.text(0, -60, "receiver", ha="center", va="top", bbox=dict(fc="white", ec="none", pad=1))
a.text(-760, -290, "with clock error", color=RED, va="bottom")
a.text(-760, 10, "true ranges", va="bottom")
a.set(xlim=(-L, L), ylim=(-700, 800), aspect="equal", xlabel="horizontal (m)", ylabel="vertical (m)", xticks=[-300, 0, 300], yticks=[-300, 0, 300])
GM, c, R = 3.986004e14, 299792458.0, 6.371e6
r = np.geomspace(6.6e6, 45e6, 40)
k = 86400e6 / c**2
sr, gr = -GM / (2 * r) * k, GM * (1 / R - 1 / r) * k
b.plot(r / 1e6, gr, "--", color=BLUE, lw=1.8)
b.plot(r / 1e6, sr, ":", color=INK, lw=2.2)
b.plot(r / 1e6, gr + sr, color=RED, lw=2.4)
b.axhline(0, color=INK, lw=0.6)
rg = 26.56e6
n = (GM * (1 / R - 1 / rg) - GM / (2 * rg)) * k
b.plot(rg / 1e6, n, "o", color=RED, ms=8)
b.text(27, n - 8.5, "GPS orbit, +38.5", color=RED)
b.text(17, 41, "gravity", color=BLUE, ha="right")
b.text(33, -14, "speed")
b.text(40, 38, "sum", color=RED)
b.set(xlim=(6, 45), ylim=(-33, 58), xlabel="orbit radius (1000 km)", ylabel=r"clock gain ($\mu$s per day)", xticks=[10, 20, 30, 40], yticks=[-20, 0, 20, 40])
fig.tight_layout()
save(fig)
