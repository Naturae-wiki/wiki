import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
z = np.linspace(0, 20, 150)
H = 4
for t0, c, ls in ((3.6, BLUE, "-"), (7.2, RED, "--")):
    t = t0 * np.exp(-z / H)
    a.plot(t * np.exp(-t) / H, z, color=c, ls=ls)
    p = H * np.log(t0)
    a.plot(np.exp(-1) / H, p, "o", color=c)
    a.text(0.096, p, f"{p:.1f} km", color=c, va="center")
a.set(xlabel=r"contribution $w$ (km$^{-1}$)", ylabel="height (km)", xlim=(0, 0.118), ylim=(0, 20))
G, Te = 6.5, 254.8
zb = np.array([0, 10])
for ze, c, ls in ((5.1, BLUE, "-"), (6.6, RED, "--")):
    b.plot(Te + G * (ze - zb), zb, color=c, ls=ls)
    b.plot(Te, ze, "o", color=c)
b.axvline(Te, color=INK, lw=0.8, ls=":")
b.text(Te - 2, 0.35, "255 K", ha="right")
b.text(Te + 3, 6.75, "raised level", color=RED)
b.text(Te - 3, 4.45, "emission level", color=BLUE, ha="right")
b.set(xlabel="temperature (K)", ylabel="height (km)", xlim=(218, 305), ylim=(0, 10))
save(fig)
