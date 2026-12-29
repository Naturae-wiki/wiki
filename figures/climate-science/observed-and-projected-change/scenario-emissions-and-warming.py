import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# straight-line paths (year, Gt CO2 per year), up to 2100
E0 = 38.0
paths = {
    "SSP1-1.9": ([2020, 2050, 2100], [1, 0, 0], GREEN),
    "SSP1-2.6": ([2020, 2075, 2100], [1, 0, 0], BLUE),
    "SSP2-4.5": ([2020, 2050, 2100], [1, 1, 0.5], INK),
    "SSP3-7.0": ([2020, 2100], [1, 2], OCHRE),
    "SSP5-8.5": ([2020, 2075, 2100], [1, 3, 3], RED),
}
assessed = {"SSP1-1.9": (1.4, 1.0, 1.8), "SSP1-2.6": (1.8, 1.3, 2.4), "SSP2-4.5": (2.7, 2.1, 3.5),
            "SSP3-7.0": (3.6, 2.8, 4.6), "SSP5-8.5": (4.4, 3.3, 5.7)}
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9))
yr = np.arange(2020, 2091)
for i, (k, (t, e, c)) in enumerate(paths.items()):
    a.plot(t, E0 * np.array(e), color=c)
    e90 = E0 * np.interp(yr, t, e)
    G = np.sum((e90[1:] + e90[:-1]) / 2)
    m, lo, hi = assessed[k]
    b.errorbar(i + 0.12, m, yerr=[[m - lo], [hi - m]], fmt="o", color=c, capsize=3)
    b.plot(i - 0.15, 0.45e-3 * (2390 + G), "s", color=c, mfc="white")
for k, x, y, c in [("1-1.9", 2036, 6, GREEN), ("1-2.6", 2060, 14, BLUE), ("2-4.5", 2080, 32, INK),
                   ("3-7.0", 2083, 58, OCHRE), ("5-8.5", 2058, 105, RED)]:
    a.text(x, y, k, color=c, ha="right" if k in ("1-1.9", "5-8.5") else "left")
a.set_xlabel("year")
a.set_ylabel("CO$_2$ emissions (Gt per year)")
a.set_ylim(-3, 122)
a.set_title("(a)", loc="left")
b.set_xticks(range(5), [k[3:] for k in paths])
b.set_xlabel("scenario (SSP)")
b.set_ylabel("warming above 1850-1900 (K)")
b.set_ylim(0, 6)
b.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
