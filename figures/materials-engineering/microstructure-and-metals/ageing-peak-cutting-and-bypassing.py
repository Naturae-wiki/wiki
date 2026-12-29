import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.ticker import NullLocator

G, b, f, gam = 26e9, 0.286e-9, 0.045, 0.10
T = G * b**2 / 2
rs = T / gam
cut = lambda r: 2 * gam**1.5 / b * np.sqrt(f * r / (np.pi * T)) / 1e6
oro = lambda r: G * b / (r * np.sqrt(np.pi / f)) / 1e6
fig, (a, c) = plt.subplots(1, 2, figsize=(9, 3.8), layout="constrained")
r1, r2 = np.linspace(0, rs, 40), np.linspace(rs, 40e-9, 40)
a.plot(r1 * 1e9, cut(r1), color=BLUE); a.plot(r2 * 1e9, cut(r2), "--", color=BLUE, lw=1)
r3 = np.linspace(5e-9, rs, 30)
a.plot(r2 * 1e9, oro(r2), color=RED); a.plot(r3 * 1e9, oro(r3), "--", color=RED, lw=1)
a.plot(rs * 1e9, cut(rs), "o", color=INK)
a.annotate("peak", (rs * 1e9, cut(rs)), (12.5, 78), va="center")
a.text(1.2, 14, "cutting", color=BLUE); a.text(25, 41, "bypassing", color=RED)
a.set(xlim=(0, 40), ylim=(0, 160), xlabel="particle radius (nm)", ylabel="added shear stress (MPa)")
t = np.logspace(-2, 4, 49)
K = rs**3 / 10
s = np.exp(135000 / 8.314 * (1 / 423.15 - 1 / 463.15))
for k, ls, col, lab, x in ((1, "-", RED, "190 °C", 0.12), (s, "--", BLUE, "150 °C", 700)):
    tt = np.sort(np.append(t, 10 * k))
    r = (K * tt / k) ** (1 / 3)
    c.semilogx(tt, np.minimum(cut(r), oro(r)), ls, color=col)
    c.text(x, 66, lab, color=col)
    c.plot(10 * k, cut(rs), "o", color=INK)
c.set(ylim=(0, 100), xlim=(1e-2, 1e4), xlabel="ageing time (h)", ylabel="added shear stress (MPa)")
c.xaxis.set_minor_locator(NullLocator()); c.set_xticks([1e-2, 1, 100, 1e4], ["0.01", "1", "100", "10000"])
a.set_xticks([0, 10, 20, 30, 40]); a.set_yticks([0, 50, 100, 150]); c.set_yticks([0, 25, 50, 75, 100])
save(fig)
