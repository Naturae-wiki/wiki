"""pH of water in equilibrium with gaseous carbon dioxide, computed from Henry's law and the
freshwater constants of carbonic acid at 25 C, for pure water and for water whose carbonate
alkalinity is held at 1 mmol/L. Used by environmental-chemistry/water-and-carbon/
carbonate-system-and-ocean-acidification."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

KH, K1, K2, Kw = 3.4e-2, 4.3e-7, 4.7e-11, 1.0e-14


def ph(p_atm, alk):
    c = KH * p_atm
    lo, hi = 2.0, 12.0
    for _ in range(60):  # bisection on the charge balance
        mid = (lo + hi) / 2
        h = 10 ** -mid
        r = c * K1 / h + 2 * c * K1 * K2 / h**2 + Kw / h - h - alk
        lo, hi = (lo, mid) if r > 0 else (mid, hi)
    return mid


ppm = np.geomspace(200, 1600, 30)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
for alk, col, ls, lab in [(0, RED, "-", "pure water"), (1e-3, BLUE, "--", "alkalinity 1 mmol/L")]:
    y = [ph(p * 1e-6, alk) for p in ppm]
    ax.plot(ppm, y, color=col, ls=ls, lw=2)
    ax.text(1650, y[-1], lab, color=col, va="center", fontsize=12)
for p in (400, 800):
    ax.axvline(p, color=INK, lw=0.8, ls=":")
ax.set_xscale("log")
ax.set_xticks([200, 400, 800, 1600])
ax.set_xticklabels(["200", "400", "800", "1600"])
ax.xaxis.set_minor_locator(plt.NullLocator())
ax.spines["bottom"].set_bounds(200, 1600)
ax.set_xlim(200, 3600)
ax.set_ylim(5, 9)
ax.set_xlabel("carbon dioxide in air (ppm)")
ax.set_ylabel("pH at 25 °C")
save(fig)
