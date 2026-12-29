import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

K = 503 / 6.371e6       # n - 1 = K p / T, p in hPa
R = 6.371e6
def trace(T, y0, elev, X, curved, N=1500, stop=0.0):
    """Ray from the eye (0, y0) at elevation elev (deg); y'' = dn/dy (+1/R over a curved Earth)."""
    f = lambda y: K * 1013.25 * (1 / T(y + 1e-4) - 1 / T(y - 1e-4)) / 2e-4 - K * 1013.25 / T(y) ** 2 * .0342 + (1 / R if curved else 0)
    h, y, v = X / N, y0, np.radians(elev)
    out = [(0, y)]
    for i in range(N):
        ym = y + v * h / 2; v += f(ym) * h; y = ym + v * h / 2
        out.append(((i + 1) * h, y))
        if y <= stop: break
    return np.array(out).T
fig, (a, b, c) = plt.subplots(1, 3, figsize=(10.2, 3.6), gridspec_kw=dict(width_ratios=[1, 1, .8]))
road = lambda y: 303.15 + 20 * np.exp(-np.maximum(y, 0) / .05)
for e, ls, col in ((-.18, "-", RED), (-.24, "-", RED), (-.29, "-", RED), (-.45, "--", INK), (.1, "-", BLUE)):
    x, y = trace(road, 1.5, e, 1000, False)
    s = slice(None, None, 25) if len(x) > 600 else slice(None, None, 60)
    a.plot(np.r_[x[s], x[-1]], np.r_[y[s], y[-1]], color=col, ls=ls, lw=1.3)
    print("road", e, x[-1], y.min(), x[y.argmin()])
a.plot(0, 1.5, "o", color=INK)
a.text(0, 1.75, "eye", fontsize=9)
a.set(xlim=(-20, 1000), ylim=(0, 3.4), xticks=[0, 500, 1000], yticks=[0, 1, 2, 3], xlabel="distance (m)", ylabel="height (m)", title="(a) hot road")
# inversion over a cold sea: 6 K warmer above a layer centred at 25 m
sea = lambda y: 278.15 + 3 * (1 + np.tanh((y - 25) / 5))
for e, ls, col in ((.02, "-", RED), (.07, "-", RED), (.10, "-", RED), (.14, "-", RED), (.20, "--", INK), (-.03, "-", BLUE)):
    x, y = trace(sea, 8, e, 30000, True)
    a_ = np.r_[np.arange(0, len(x), 75), len(x) - 1]
    b.plot(x[a_] / 1e3, y[a_], color=col, ls=ls, lw=1.3); print("sea", e, x[-1], y.max(), y[-1])
x = np.linspace(0, 30000, 40)
b.axhspan(20, 30, color=OCHRE, alpha=.25, lw=0)
b.text(29, 27.5, "inversion", fontsize=8, ha="right")
b.plot(0, 8, "o", color=INK); b.text(-.2, 3.5, "eye", fontsize=9)
b.set(xlim=(-.8, 30), ylim=(0, 50), xticks=[0, 10, 20, 30], yticks=[0, 25, 50], xlabel="distance (km)", ylabel="height (m)", title="(b) cold sea")
h = np.r_[np.linspace(0, 5, 21), np.linspace(6, 45, 18)]
c.plot(h, 1 / np.tan(np.radians(h + 7.31 / (h + 4.4))), color=BLUE)
h2 = np.linspace(3.5, 45, 25)
c.plot(h2, np.degrees(K * 1013.25 / 283.15) * 60 / np.tan(np.radians(h2)), color=INK, ls="--", lw=1.2)
c.axhspan(31, 33, color=OCHRE, alpha=.3, lw=0); c.text(44, 31.9, "Sun's disc", ha="right", va="center", fontsize=8)
c.annotate("flat layers", (4.2, 13.2), (14, 17), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.8))
c.set(xlim=(0, 45), ylim=(0, 36), xticks=[0, 10, 20, 45], yticks=[0, 10, 20, 30], xlabel="altitude (°)", ylabel="refraction (arcmin)", title="(c) stars and Sun")
fig.tight_layout()
save(fig)
# strip indentation, comments and spare decimals of the paths to keep the file light
import re
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\n\s+", "\n", re.sub(r"<!--.*?-->", "", svg.read_text()))
svg.write_text(re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\.\d\d)\d+", r"\1", m[0]), text))
