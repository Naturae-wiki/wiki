"""What separates the high and low values of the Hubble constant.

(a) Published values with one-sigma errors: the first three rest on the early universe and the standard
model, the others on distances at low redshift (sources listed on the page).
(b) Offset in magnitudes between the distance moduli for H0 = 67.24 and H0 = 73.5 km/s/Mpc,
5 log10(73.5/67.24) = 0.19, compared with the error made by a random velocity of 250 km/s,
(5/ln 10) 250 km/s / (cz). Shaded: the redshift window 0.023 to 0.15.
Used by content/extragalactic-astronomy/distances-and-scaling-relations/hubble-constant-and-the-hubble-tension.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams.update({"font.size": 13, "svg.fonttype": "none"})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 4.8), gridspec_kw={"width_ratios": [1.25, 1]})
rows = [("Planck", 67.4, .5, .5, 0), ("Planck + SPT + ACT", 67.24, .35, .35, 0),
        ("nucleosynthesis + BAO", 68.51, .58, .58, 0), ("red giants + supernovae", 70.39, 1.94, 1.94, 1),
        ("Cepheids + supernovae", 73.04, 1.04, 1.04, 1), ("distance network", 73.5, .81, .81, 1),
        ("maser discs", 73.9, 3.0, 3.0, 1), ("lens time delays", 71.6, 3.3, 3.9, 1)]
for i, (name, v, lo, hi, late) in enumerate(rows):
    a.errorbar(v, -i, xerr=[[lo], [hi]], fmt="o" if late else "s", color=RED if late else BLUE, ms=7, capsize=3, lw=1.8)
a.axvspan(67.24 - .35, 67.24 + .35, color=BLUE, alpha=0.15, lw=0)
a.axvspan(73.5 - .81, 73.5 + .81, color=RED, alpha=0.15, lw=0)
a.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows])
a.set_ylim(-7.6, 0.6)
a.set_xticks([66, 68, 70, 72, 74, 76])
a.set_xlabel("H₀ (km/s per Mpc)")
a.set_title("(a) squares: early, discs: late")
z = np.logspace(np.log10(0.004), np.log10(0.2), 40)
e = 5 / np.log(10) * 250 / (299792.458 * z)
b.axvspan(0.023, 0.15, color=OCHRE, alpha=0.18, lw=0)
b.plot(z, e, color=INK)
b.axhline(5 * np.log10(73.5 / 67.24), color=RED, ls="--")
b.text(0.2, 0.213, "gap in dispute, 0.19", color=RED, ha="right", fontsize=12.5)
b.text(0.0098, 0.345, "random velocity\n250 km/s", fontsize=12.5, va="center")
b.text(0.0587, 0.42, "window used", ha="center", fontsize=12.5)
b.set_xscale("log")
b.set_xticks([0.005, 0.01, 0.023, 0.05, 0.15], ["0.005", "0.01", "0.023", "0.05", "0.15"])
b.minorticks_off()
b.set_ylim(0, 0.46)
b.set_xlabel("redshift")
b.set_ylabel("magnitudes")
b.set_title("(b) why not nearer galaxies")
fig.tight_layout(w_pad=2)
save(fig)
