"""Schematic light curves of four kinds of variable star, drawn in magnitudes (brighter upwards):
a Cepheid with the 5.4 day period of Delta Cephei (rapid rise, slow decline), an RR Lyrae star
with an illustrative period of 0.6 day, the eclipsing binary Algol (period 2.867 days, primary
eclipse to one third of normal brightness, 1.19 mag) and a classical nova (sudden rise, decline
over months). Shapes and the Cepheid and RR Lyrae amplitudes are illustrative. Used by the page
stellar-astronomy/variable-stars/classification-of-variable-stars."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small


def saw(ph, rise=0.15):
    """Brightness in 0..1 over one cycle: fast linear rise, slower decline."""
    ph = ph % 1
    return np.where(ph < rise, ph / rise, 1 - (ph - rise) / (1 - rise))


fig, axs = plt.subplots(2, 2, figsize=(9, 5.4))
t = np.linspace(0, 16, 120)
axs[0, 0].plot(t, 4.3 - 0.8 * saw(t / 5.4), color=RED)
axs[0, 0].set_title("pulsating: Cepheid, period 5.4 d")
axs[0, 0].set_xlabel("time (days)")
t = np.linspace(0, 1.8, 120)
axs[0, 1].plot(t, 0.8 - 0.8 * saw(t / 0.6, 0.12), color=BLUE)
axs[0, 1].set_title("pulsating: RR Lyrae, period under 1 d")
axs[0, 1].set_xlabel("time (days)")
t = np.linspace(0, 6.5, 400)
ph = (t / 2.867 + 0.25) % 1
m = 2.1 + 1.19 * np.exp(-((ph - 0.5) / 0.028) ** 2) + 0.06 * np.exp(-((ph % 1) / 0.03) ** 2) \
    + 0.06 * np.exp(-((ph - 1) / 0.03) ** 2)
axs[1, 0].plot(t, m, color=GREEN)
axs[1, 0].set_title("eclipsing: Algol, period 2.867 d")
axs[1, 0].set_xlabel("time (days)")
t = np.linspace(-20, 300, 160)
mag = np.where(t < 0, 15.0, np.where(t < 3, 15 - 11 * t / 3, 4 + 3.5 * np.log10(1 + np.maximum(t - 3, 0) / 4)))
axs[1, 1].plot(t, mag, color=OCHRE)
axs[1, 1].set_title("cataclysmic: classical nova (schematic)")
axs[1, 1].set_xlabel("time (days)")
for a in axs.flat:
    a.invert_yaxis()
    a.set_ylabel("magnitude")
    a.locator_params(nbins=4)
fig.tight_layout()
save(fig)
