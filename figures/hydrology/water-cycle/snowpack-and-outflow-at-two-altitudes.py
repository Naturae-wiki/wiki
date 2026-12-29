"""Degree-day model of a snowpack at two altitudes: snow water equivalent and monthly outflow.
Used by hydrology/water-cycle/snow-hydrology."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

DDF, P = 4.0, 3.0  # mm/(K day), mm/day


def run(mean):
    """Two years from 1 October; the second is kept."""
    w, swe, out = 0.0, [], []
    for d in range(730):
        T = mean - 9.0 * np.cos(2 * np.pi * (d - 107) / 365)  # coldest in mid January
        snow = P if T <= 0 else 0.0
        w += snow
        melt = min(w, DDF * max(T, 0))
        w -= melt
        swe.append(w)
        out.append(P - snow + melt)
    return np.array(swe[365:]), np.array(out[365:])


ends = np.cumsum([0, 31, 30, 31, 31, 28, 31, 30, 31, 30, 31, 31, 30])
mid = np.arange(12)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.7))
for mean, c, ls, name, dx in ((7.0, OCHRE, "--", "1000 m", -0.2), (0.5, BLUE, "-", "2000 m", 0.2)):
    swe, out = run(mean)
    m = [out[i:j].sum() for i, j in zip(ends[:-1], ends[1:])]
    print(name, "max SWE", swe.max(), "day", swe.argmax(), "gone", np.where(swe > 0)[0][[0, -1]], "monthly", np.round(m), sum(m), "peak", out.max())
    a.plot(np.arange(0, 365, 3) / 365 * 12, swe[::3], color=c, ls=ls, lw=2.2, label=name)
    b.bar(mid + 0.5 + dx, m, 0.4, color=c, label=name)
for ax in (a, b):
    ax.set_xticks(mid + 0.5, list("ONDJFMAMJJAS"))
    ax.set_xlim(0, 12)
    ax.legend(frameon=False, loc="upper left")
a.set_ylabel("snow water equivalent (mm)")
b.set_ylabel("rain + melt (mm per month)")
fig.tight_layout()
save(fig)
