import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

# Model transformation of the page: nucleation and growth rates, then the Avrami equation.
kB, R = 1.381e-23, 8.314
Te, H, gamma, S, Vm, Q, N0, v0 = 1000.0, 6e8, 0.10, 0.05, 7.1e-6, 1.5e5, 1e35, 30.0

def rate(T):
    G = H * (Te - T) / Te
    W = S * 16 * np.pi * gamma ** 3 / (3 * G ** 2)
    N = N0 * np.exp(-W / (kB * T) - Q / (R * T))
    v = v0 * np.exp(-Q / (R * T)) * (1 - np.exp(-G * Vm / (R * T)))
    return np.pi / 3 * N * v ** 3

time = lambda T, y: (-np.log(1 - y) / rate(T)) ** 0.25

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4))
y = np.r_[1e-4, 0.002, 0.01, 0.03, np.linspace(0.07, 0.93, 11), 0.97, 0.99, 0.998, 0.9999]
for T, c, ls in [(850, RED, "-"), (900, INK, "--"), (700, BLUE, "-.")]:
    a.plot(np.r_[1, time(T, y), 1000], np.r_[0, y, 1], color=c, ls=ls, label=f"{T} K")
a.axhline(0.5, color=INK, lw=0.7, ls=":")
a.legend(loc="upper left", handlelength=2.6)
a.set(xscale="log", xlim=(1, 1000), ylim=(0, 1.02), xlabel="time (s)", ylabel="transformed", yticks=[0, 0.5, 1])

T = np.linspace(620, 935, 35)
for y, c, ls, lab in [(0.01, BLUE, "--", "1 %"), (0.5, INK, "-", "50 %"), (0.99, RED, "-.", "99 %")]:
    b.plot(time(T, y), T, color=c, ls=ls, label=lab)
b.axhline(Te, color=INK, lw=1, ls=":")
b.text(1.3, 1005, "equilibrium")
b.text(3.3, 836, "nose", ha="right", va="center")
b.legend(loc="center right", handlelength=2.6)
b.set(xscale="log", xlim=(1, 1e5), ylim=(600, 1040), xlabel="time (s)", ylabel="temperature (K)", yticks=[600, 700, 800, 900, 1000])
for ax in (a, b):
    ax.minorticks_off()
fig.tight_layout()
save(fig)
