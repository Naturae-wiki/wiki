"""Left: blackbody spectra at four temperatures, scaled to the same flux at 550 nm, with the
B and V bands marked, to show why the colour index B - V falls as the temperature rises.
Right: the bolometric correction of a blackbody seen through a top-hat V band (500-600 nm),
with the zero point fixed so that a 5772 K blackbody has BC_V = -0.09 (the solar value
M_V - M_bol = 4.83 - 4.74 used on the magnitudes page). Real stars depart from this curve
because of absorption lines and molecular bands. Used by the page
stellar-astronomy/spectra-and-classification/colour-indices-and-bolometric-corrections."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

h, c, k, sig = 6.62607015e-34, 2.99792458e8, 1.380649e-23, 5.670374e-8


def planck(lam, T):
    return 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * k * T))


plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6))
lam = np.linspace(200e-9, 1100e-9, 40)
spots = {4000: (1000, 1.05), 6000: (1000, 0.5), 10000: (330, 2.35), 20000: (380, 3.5)}
for T, col, ls in ((4000, RED, "-"), (6000, OCHRE, "--"), (10000, GREEN, "-."), (20000, BLUE, ":")):
    y = planck(lam, T) / planck(550e-9, T)
    a.plot(lam * 1e9, y, color=col, ls=ls, lw=2)
    x, yy = spots[T]
    a.text(x, yy, f"{T} K", color=col, va="center", ha="left", fontsize=11)
a.axvspan(395, 485, color=BLUE, alpha=0.12)
a.axvspan(505, 595, color=OCHRE, alpha=0.15)
a.text(440, 3.0, "B", ha="center", fontsize=13)
a.text(550, 3.0, "V", ha="center", fontsize=13)
a.set_xlim(200, 1100)
a.set_ylim(0, 4)
a.set_xticks([200, 400, 600, 800, 1000])
a.set_xlabel("wavelength (nm)")
a.set_ylabel("flux per wavelength, 1 at 550 nm")

T = np.geomspace(2500, 40000, 28)
lv = np.linspace(500e-9, 600e-9, 41)
fv = np.array([np.trapezoid(planck(lv, t), lv) for t in T])
bc = 2.5 * np.log10(fv / (sig * T**4))
sun = 2.5 * np.log10(np.trapezoid(planck(lv, 5772), lv) / (sig * 5772.0**4))
bc += -0.09 - sun
b.plot(T, bc, color=INK, lw=2)
b.set_xscale("log")
b.set_xticks([3000, 5000, 10000, 20000, 40000])
b.set_xticklabels(["3000", "5000", "10 000", "20 000", "40 000"])
b.minorticks_off()
b.axhline(0, color="#8a837c", lw=0.8)
b.plot([5772], [-0.09], "o", color=INK)
b.text(5772, -0.55, "Sun", ha="center", fontsize=11)
b.set_xlabel("temperature (K)")
b.set_ylabel("BC in V (magnitudes)")
b.set_ylim(-4.5, 0.5)
fig.tight_layout()
save(fig)
