import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = 2 * 7.292e-5 * np.sin(np.pi / 4)
G = 400 / 3e5 / 1.2
Vg = G / f
low = lambda R: -f * R / 2 + np.sqrt((f * R / 2)**2 + G * R)
high = lambda R: f * R / 2 - np.sqrt(np.maximum((f * R / 2)**2 - G * R, 0))
Rs = 4 * G / f**2
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.6), width_ratios=[1, 1.15])

for x0, name, sign, V in [(0, "L", 1, low(5e5)), (3.0, "H", -1, high(5e5))]:
    th = np.linspace(0, 2 * np.pi, 40)
    for r in (0.55, 1.0):
        a.plot(x0 + r * np.cos(th), r * np.sin(th), color=INK, lw=0.8, alpha=0.6)
    a.text(x0, 0, name, ha="center", va="center", fontsize=18)
    s = 0.55
    # force arrows are to scale, in units of the pressure force
    p = (x0, 1.0)
    a.plot(*p, "o", color=INK, ms=6)
    arrow(a, p, (-sign * V / Vg * 0.8, 0), color=INK)
    a.text(p[0] - sign * (V / Vg * 0.8 + 0.08), 1.0, "wind", ha="right" if sign > 0 else "left", va="center")
    arrow(a, (p[0] + 0.0, 1.0), (0, -sign * s), color=RED)
    arrow(a, (p[0] + 0.0, 1.0), (0, sign * s * V / Vg), color=BLUE)
    a.text(p[0] + 0.12, 1.0 - sign * s * 0.6, "pressure", color=RED, va="center")
    a.text(p[0] + 0.12, 1.0 + sign * s * 0.6, "Coriolis", color=BLUE, va="center")
a.set(xlim=(-1.6, 4.9), ylim=(-1.2, 2.3))
bare(a)

R = np.linspace(0, 1, 40)**2 * 2e6
Rh = Rs * (1 + np.linspace(0, 1, 30)**2 * (2e6 / Rs - 1))
b.plot(R / 1e3, 0 * R + Vg, "--", color=INK)
b.plot(R / 1e3, low(R), color=BLUE)
b.plot(Rh / 1e3, high(Rh), color=RED)
Rc = np.linspace(0, 420, 25) * 1e3
b.plot(Rc / 1e3, np.sqrt(G * Rc), ":", color=INK)
b.axvline(Rs / 1e3, ymax=high(Rs) / 25, color=INK, lw=0.8)
b.text(440, 1, "left of this line: no\nbalanced flow round a high", fontsize=9)
b.text(1150, 13.2, "round a high", color=RED)
b.text(1150, 8.4, "round a low", color=BLUE)
b.text(660, 11.05, "geostrophic")
b.text(20, 22.6, "cyclostrophic")
b.set(xlabel="radius (km)", ylabel="wind speed (m/s)", xlim=(0, 2000), ylim=(0, 25),
      xticks=[0, 1000, 2000], yticks=[0, 10, 20])
fig.tight_layout()
save(fig)
