"""Schematic HR diagram of the classical instability strip: a narrow, nearly vertical band
(edges drawn schematically, not from a model), with the page's two worked-example stars, a
Cepheid of 5000 solar luminosities at 5800 K and an RR Lyrae star of 50 solar luminosities at
6500 K, and dotted lines of constant radius. Used by
content/stellar-astronomy/variable-stars/instability-strip.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

fig, ax = plt.subplots(figsize=(6.4, 4.6))
# schematic strip: blue and red edges as straight lines in log T, log L
logL = np.array([0.0, 4.6])
blue = np.log10([7600, 6000]); red = np.log10([6600, 4900])
ax.fill_betweenx(logL, red, blue, color=OCHRE, alpha=0.25, lw=0)
ax.plot(blue, logL, color=BLUE, lw=2); ax.plot(red, logL, color=RED, lw=2, ls="--")
ax.text(np.log10(8600), 1.0, "blue edge", color=BLUE, fontsize=12, ha="center")
ax.text(np.log10(4900), 2.5, "red edge", color=RED, fontsize=12, ha="center")
# constant radius lines, L = R^2 (T/5772)^4
T = np.logspace(np.log10(4000), np.log10(10000), 20)
for R, y in ((5, 0), (70, 0)):
    ax.plot(np.log10(T), np.log10(R**2 * (T / 5772) ** 4), color="#8a837c", lw=1, ls=":")
ax.text(np.log10(9800), np.log10(5**2 * (9800 / 5772) ** 4) + 0.15, "R = 5 Rsun", fontsize=12, ha="left")
ax.text(np.log10(9800), np.log10(70**2 * (9800 / 5772) ** 4) - 0.35, "R = 70 Rsun", fontsize=12, ha="left")
for L, Te, name, tx in ((5000, 5800, "Cepheid example", 5000), (50, 6500, "RR Lyrae example", 5700)):
    ax.plot(np.log10(Te), np.log10(L), "o", color=INK, ms=7)
    ax.plot([np.log10(Te), np.log10(tx) + 0.004], [np.log10(L)] * 2, color=INK, lw=1)
    ax.text(np.log10(tx), np.log10(L), name, fontsize=12, va="center", ha="left")
ax.set_xlim(np.log10(10000), np.log10(4000))
ax.set_ylim(0, 4.6)
ax.set_xticks(np.log10([10000, 8000, 6000, 4000])); ax.set_xticklabels(["10000", "8000", "6000", "4000"])
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_xlabel("effective temperature (K)")
ax.set_ylabel("log10 of L / L_sun")
save(fig)
