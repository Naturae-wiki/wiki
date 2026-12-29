import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# slab glacier: slope 0.1, thickness 90 m w.e., balance gradient 0.0075 per year, top at 3250 m
top, s, beta, Hw, E0 = 3250.0, 0.1, 0.0075, 90.0, 3000.0
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.7))
z = np.array([2650.0, 3300.0])
a.plot(beta * (z - E0), z, color=BLUE, label="before")
a.plot(beta * (z - E0 - 50), z, color=RED, label="after")
a.axvline(0, color=INK, lw=0.8)
a.axhline(3000, color=BLUE, lw=0.8, ls=":")
a.axhline(3050, color=RED, lw=0.8, ls=":")
a.text(-2.7, 3055, "equilibrium lines", fontsize=9, color=RED, va="bottom")
a.set(xlabel="mass balance $b$ (m w.e. per year)", ylabel="altitude (m)", xlim=(-2.9, 2.2), ylim=(2650, 3300))
a.legend(loc="lower right", fontsize=9)
a.text(0.03, 0.93, "(a)", transform=a.transAxes)
t = np.arange(0, 201, 5.0)
for dE, c in ((50, RED), (25, OCHRE)):
    L, out = 5000.0, []
    for _ in t:
        out.append(L / 1000)
        for k in range(50):
            L += 0.1 * beta * L * (top - s * L / 2 - E0 - dE) / Hw
    b.plot(t, out, color=c, label=f"line up by {dE} m")
b.axvline(48, color=INK, lw=0.8, ls=":")
b.text(51, 4.93, r"$\tau=48$ years", fontsize=9)
b.set(xlabel="years after the change", ylabel="glacier length (km)", xlim=(0, 200), ylim=(3.8, 5.05))
b.legend(loc="center right", fontsize=9)
b.text(0.03, 0.05, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
