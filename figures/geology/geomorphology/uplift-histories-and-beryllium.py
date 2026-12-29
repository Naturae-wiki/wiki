import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.6))
tau, r = 4.0, 2670 / 3300      # Ma, density ratio

# Left: mean height h above base level. Surface: dh/dt = U - (1 - r) h/tau
te = tau / (1 - r)
t = np.linspace(0, 60, 31)
def run(U, h0=0.0):
    h, out, dt = h0, [h0], 0.01
    for i in range(1, 6001):
        h += dt * (U((i - .5) * dt) - (1 - r) * h / tau)
        if i % 200 == 0:
            out.append(h)
    return np.array(out)
a.plot(t, run(lambda s: 0.0, 3.0), color=INK, ls="--", lw=1.8)
a.plot(t, run(lambda s: 3.0 / te), color=BLUE, lw=2.2)
a.plot(t, run(lambda s: 0.24 * np.sin(np.pi * s / 40) ** 2 if s < 40 else 0.0), color=RED, ls="-.", lw=1.8)
a.text(1.5, 3.08, "sudden uplift (Davis)", fontsize=8.5, va="bottom")
a.text(59, 2.95, "constant uplift", fontsize=8.5, ha="right", color=BLUE, va="bottom")
a.text(43, 2.05, "waxing, waning\nuplift (Penck)", fontsize=8.5, color=RED, va="center")
a.set_xlim(0, 60); a.set_ylim(0, 3.6); a.set_xticks([0, 20, 40, 60]); a.set_yticks([0, 1, 2, 3])
a.set_xlabel("time (million years)"); a.set_ylabel("height (km)")

# Right: steady 10Be concentration against erosion rate
e = np.logspace(-1, 3, 17)                       # m/Ma
P, zs, lam = 4.0, 160 / 2.7, np.log(2) / 1.387e6
N = P / (lam + e * 1e-4 / zs)
b.loglog(e, N, color=BLUE, lw=2.2)
b.loglog(e, P * zs / (e * 1e-4), color=INK, lw=1.1, ls="--")
b.plot([23.4], [1e5], "o", color=RED, ms=6)
b.annotate("worked example", (23.4, 1e5), (40, 1.6e5), fontsize=9)
b.text(0.13, 1.6e6, "decay limit", fontsize=9, va="top")
b.set_ylim(1e3, 5e7); b.set_xlim(0.1, 1000)
b.set_xticks([.1, 1, 10, 100, 1000], ["0.1", "1", "10", "100", "1000"]); b.set_yticks([1e3, 1e5, 1e7]); b.minorticks_off()
b.set_xlabel("erosion rate (m/Ma)"); b.set_ylabel(r"$^{10}$Be (atoms per gram)")
fig.tight_layout()
save(fig)
