import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rho, Om, R = 1025, 7.292e-5, 6.371e6
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.4))

f, A, tau = 2 * Om * np.sin(np.pi / 4), 0.02, 0.10
d = np.sqrt(2 * A / f)
W = lambda z: 100 * np.sqrt(2) * tau / (rho * f * d) * np.exp((1 + 1j) * z / d - 1j * np.pi / 4)
s = W(-np.linspace(0, 70, 120))
a.plot(s.real, s.imag, color=BLUE, lw=1.2)
for z in range(0, 45, 5):
    arrow(a, (0, 0), (W(-z).real, W(-z).imag), color=BLUE, lw=1.4)
for z in (0, 10, 20, 30):
    p = W(-z) + 0.35 * W(-z) / abs(W(-z)) * ({0: 1, 30: 2.2}.get(z, 1.4))
    a.text(p.real, p.imag, f"{z} m", ha="center" if z else "left", va="top" if z else "center", color=BLUE)
arrow(a, (0, 0), (5, 0), color=OCHRE, lw=2.5)
a.text(4.9, 0.25, "wind", color=OCHRE, ha="right", va="bottom")
arrow(a, (0, 0), (0, -5.4), color=RED, lw=2.5)
a.text(-0.2, -5, "transport", color=RED, ha="right")
a.set_aspect("equal")
a.set_xlim(-2.6, 6.2)
a.set_ylim(-6, 1.4)
a.set_xlabel("eastward current (cm/s)")
a.set_ylabel("northward current (cm/s)")

lat = np.linspace(15, 45, 100)
L = np.radians(30) * R
ph = np.pi * (lat - 15) / 30
fl, be = 2 * Om * np.sin(np.radians(lat)), 2 * Om * np.cos(np.radians(lat)) / R
tx, dt = -0.1 * np.cos(ph), 0.1 * np.pi / L * np.sin(ph)
we = (-dt / (rho * fl) + be * tx / (rho * fl**2)) * 3.156e7
b.plot(we, lat, color=BLUE)
b.axvline(0, color=INK, lw=1)
b.plot([-39.8], [30], "o", color=INK)
b.text(-36, 30, "worked example", va="center")
b.text(-58, 41, "pumping\n(down)", color=BLUE)
b.set_xlim(-60, 12)
b.set_ylim(14, 46)
b.set_xlabel("$w_\\mathrm{E}$ (metres per year)")
b.set_ylabel("latitude (degrees north)")
fig.tight_layout()
save(fig)
