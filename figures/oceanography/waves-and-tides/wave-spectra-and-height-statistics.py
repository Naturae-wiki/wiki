import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = 9.81
U = 15.0


def pm(w):
    return 0.0081 * g**2 / w**5 * np.exp(-0.74 * (g / U / w)**4)


def jonswap(w, X):
    wp = 22 * (g**2 / (U * X))**(1 / 3)
    s = np.where(w <= wp, 0.07, 0.09)
    al = 0.076 * (U**2 / (X * g))**0.22
    return al * g**2 / w**5 * np.exp(-1.25 * (wp / w)**4) * 3.3**np.exp(-(w - wp)**2 / (2 * s**2 * wp**2))


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
w = np.linspace(0.3, 2, 130)
a.plot(w, jonswap(w, 50e3), color=GREEN, label="JONSWAP, 50 km")
a.plot(w, jonswap(w, 100e3), color=OCHRE, label="JONSWAP, 100 km")
a.plot(w, jonswap(w, 200e3), color=RED, label="JONSWAP, 200 km")
a.plot(w, pm(w), color=INK, ls="--", label="Pierson-Moskowitz")
a.set(xlabel=r"angular frequency $\omega$ (rad/s)", ylabel=r"$S(\omega)$ (m$^2$ s)", xlim=(0.3, 2), ylim=(0, 6))
a.legend(frameon=False)

r = np.linspace(0, 2.4, 50)
b.semilogy(r, np.exp(-2 * r**2), color=BLUE)
for q, lab in ((1, "1 in 7.4"), (1.5174, "1 in 100"), (2, "1 in 3000")):
    b.plot(q, np.exp(-2 * q**2), "o", color=RED, ms=5)
    b.text(q - 0.06, np.exp(-2 * q**2) / 1.35, lab, ha="right", va="top")
b.axvspan(2, 2.4, color=OCHRE, alpha=0.2, lw=0)
b.text(2.2, 2.2e-2, "rogue", color=OCHRE, ha="center")
b.set_yticks([1, 1e-2, 1e-4], ["1", "0.01", "0.0001"])
b.minorticks_off()
b.set(xlabel=r"wave height / $H_\mathrm{s}$", ylabel="fraction of higher waves", xlim=(0, 2.4), ylim=(1e-5, 1.5))
save(fig)
