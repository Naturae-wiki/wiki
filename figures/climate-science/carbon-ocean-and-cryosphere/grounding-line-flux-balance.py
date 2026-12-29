import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# upper: schematic section on an idealised bed; lower: grounding-line flux (text formula) and accumulation
yr, g, ri, rw, n, m, A, C, acc = 3.156e7, 9.81, 917.0, 1028.0, 3, 1 / 3, 4.2e-25, 7.624e6, 0.3
depth = lambda x: 540 + 110 * np.cos(2 * np.pi * (x - 900) / 600)
K = (A * (ri * g) ** (n + 1) * (1 - ri / rw) ** n / (4 ** n * C)) ** (1 / (m + 1)) * yr
q = lambda x: K * (rw / ri * depth(x)) ** ((m + n + 3) / (m + 1))
x = np.linspace(600, 1500, 61)
f = q(x) - acc * x * 1e3
roots = [x[i] - f[i] * (x[i + 1] - x[i]) / (f[i + 1] - f[i]) for i in range(len(x) - 1) if f[i] * f[i + 1] < 0]
print("roots", roots, [float(depth(r)) for r in roots])
fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 5.4), sharex=True, height_ratios=[1.1, 1])
G = roots[-1]
Hg = rw / ri * depth(G)
xi = G - (G - 600) * np.linspace(1, 0, 40) ** 2
s = Hg - depth(G) + 52 * np.sqrt(G - xi)
xs = np.linspace(G, 1460, 3)
Hs = Hg - (Hg - 300) * (xs - G) / (1460 - G)
a.fill_between([600, 1500], 0, -1000, color="#9dbbd0", lw=0)
a.fill_between(xi, s, -depth(xi), color="#dfe8ee", lw=0)
a.fill_between(xs, Hs * (1 - ri / rw), -Hs * ri / rw, color="#dfe8ee", lw=0)
a.plot(np.r_[xi, xs], np.r_[s, Hs * (1 - ri / rw)], color=INK, lw=1.5)
a.plot(xs, -Hs * ri / rw, color=INK, lw=1.5)
a.fill_between(x, -depth(x), -1000, color="#c9b79c", lw=0)
a.plot(x, -depth(x), color=OCHRE)
a.text(850, 350, "grounded ice"); a.text(1385, 130, "ice shelf", fontsize=9); a.text(820, -880, "bed")
a.annotate("grounding line", (G, -depth(G)), (1150, -900), arrowprops=dict(arrowstyle="->", color=INK), fontsize=9)
a.set(ylim=(-1000, 1600), ylabel="height (m)", yticks=[-1000, 0, 1000])
b.plot(x, q(x) / 1e6, color=RED, label="flux out")
b.plot(x, acc * x * 1e3 / 1e6, color=BLUE, label="snowfall")
for i, r in enumerate(roots):
    st = i != 1
    b.plot(r, acc * r / 1e3, "o", color=INK, mfc=INK if st else "white", ms=7, zorder=5)
    b.annotate("stable" if st else "unstable", (r, acc * r / 1e3), (8, -13) if st else (8, 6), textcoords="offset points", fontsize=9)
b.set(xlabel="distance from the ice divide (km)", ylabel=r"flux (km$^2$ per year)", xlim=(600, 1500), ylim=(0, 1.5), yticks=[0, 0.5, 1, 1.5])
b.legend(loc="upper left", fontsize=9)
fig.tight_layout()
save(fig)
