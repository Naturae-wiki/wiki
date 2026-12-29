import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f = 2 * 7.292e-5 * np.sin(np.pi / 4)
G, k = 100 / 1e5 / 1.2, 5e-5
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3))

t = np.linspace(0, 24, 49)
c = k + 1j * f
v = G / c * (1 - np.exp(-c * t * 3600))
a.plot(t, 0 * t + G * 1e3, color=INK)
a.plot(t, f * abs(v) * 1e3, "--", color=BLUE)
a.plot(t, k * abs(v) * 1e3, ":", color=RED)
a.text(13.5, 0.855, "pressure gradient", color=INK)
a.text(13.5, 0.63, "Coriolis", color=BLUE)
a.text(12.5, 0.41, "friction", color=RED)
a.set(xlabel="hours after release", ylabel="10⁻³ m/s²",
      xlim=(0, 24), ylim=(0, 1.05), xticks=[0, 6, 12, 18, 24], yticks=[0, 0.5, 1])

L = np.array([1e2, 1e7])
U = 10
b.loglog(L, U**2 / L, color=INK)
b.loglog(L, 0 * L + f * U, "--", color=BLUE)
b.loglog(L, 0 * L + k * U, ":", color=RED)
b.axvline(U / f, color=INK, lw=0.8, ls="-.")
b.text(1.3e5, 0.25, "$Ro = 1$", color=INK, va="center")
b.text(4e2, 0.32, "acceleration", color=INK)
b.text(1.5e2, 1.25e-3, "Coriolis", color=BLUE)
b.text(1.5e2, 2.2e-4, "friction", color=RED)
b.set(xlabel="size of the motion (m)", ylabel="m/s²",
      xlim=(1e2, 1e7), ylim=(1e-5, 1), xticks=[1e2, 1e4, 1e6], yticks=[1e-5, 1e-3, 1e-1])
b.minorticks_off()
fig.tight_layout()
save(fig)
