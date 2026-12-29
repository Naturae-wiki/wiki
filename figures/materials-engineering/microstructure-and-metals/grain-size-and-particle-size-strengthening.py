import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, c) = plt.subplots(1, 2, figsize=(9.4, 4.3))
# Hall-Petch line, sigma_0 = 70 MPa, k = 0.74 MPa m^0.5; d in micrometres, x = d^-0.5 in mm^-0.5
x = np.array([0, 18.0])
a.plot(x, 70 + 0.74 * np.sqrt(1000) * x, color=BLUE)
for d in (100, 25, 4):
    q, s = (d / 1000) ** -0.5, 70 + 0.74 / np.sqrt(d * 1e-6)
    a.plot(q, s, "o", color=INK)
    a.text(q + 0.5, s - 12, f"{d} µm", va="top", fontsize=10)
a.text(0.4, 62, r"$\sigma_0$", va="top")
a.set(xticks=range(0, 21, 5), yticks=range(0, 501, 100), xlim=(0, 20), ylim=(0, 520), xlabel=r"$d^{-1/2}$  ($\mathrm{mm}^{-1/2}$)",
      ylabel="yield strength (MPa)")

# particles: aluminium matrix, volume fraction f; gap between particle surfaces in the slip plane
G, b, f = 26e3, 0.286, 0.03
gap = lambda r: r * (np.sqrt(2 * np.pi / (3 * f)) - np.pi / 2)
oro = lambda r: G * b / gap(r)
rc = 5.0
cut = lambda r: oro(rc) * np.sqrt(r / rc)
r1, r2 = np.linspace(0, rc, 25), np.linspace(rc, 25, 30)
c.plot(r1, cut(r1), color=BLUE)
c.plot(r2, cut(r2), color=BLUE, ls=":", lw=1.3)
c.plot(r2, oro(r2), color=RED)
r3 = np.linspace(3.4, rc, 10)
c.plot(r3, oro(r3), color=RED, ls=":", lw=1.3)
c.plot(rc, oro(rc), "o", color=INK)
c.text(6.3, 205, "peak", fontsize=10, va="center")
c.text(3.4, 95, "cut", color=BLUE)
c.text(14, 95, "bypassed", color=RED)
c.set(yticks=range(0, 301, 100), xlim=(0, 25), ylim=(0, 330), xlabel="particle radius (nm)",
      ylabel="added shear stress (MPa)")
fig.tight_layout()
save(fig)
