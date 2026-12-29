"""Computed cross-section of one depositional sequence, and the relative sea level that made it.
Model: eustatic cosine (range 40 m, 1 Myr) plus uniform subsidence 60 m/Myr; constant supply;
shoreline found at each step by balancing sediment volume. Not a real basin."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

a, T, s, q = 20.0, 1.0, 60.0, 5.0e6        # m, Myr, m/Myr, m^2/Myr (5 m^2 per year)
plain, front, ramp = 1 / 5000, 1 / 150, 1 / 1000
X = np.linspace(-40e3, 90e3, 2601); dx = X[1] - X[0]
E = lambda t: a * np.cos(2 * np.pi * t / T)
R = lambda t: E(t) - a + s * t
bed = -ramp * X
n = 200; ts = np.linspace(0, 1.08, 217)
lines, shore = [], []
prof = lambda xs, z: z + np.where(X < xs, plain * (xs - X), -front * (X - xs))
for i, t in enumerate(ts):
    z = R(t)
    # coordinates fixed to the rock: sea level is relative sea level R(t)
    if i:
        lo, hi = -40e3, 90e3
        for _ in range(50):
            m = 0.5 * (lo + hi)
            v = np.clip(prof(m, z) - bed, 0, None).sum() * dx
            lo, hi = (m, hi) if v < q * (ts[1] - ts[0]) else (lo, m)
        bed = np.maximum(bed, prof(m, z)); shore.append(m)
    lines.append(bed.copy())
shore = np.array([shore[0]] + shore)
rate = s - 2 * np.pi * a / T * np.sin(2 * np.pi * ts / T)
fall = np.where((rate < 0) & (ts < 0.9))[0]
i1, i2 = fall[0], fall[-1]                                # start and end of the fall
i3 = i2 + np.argmax(shore[i2:]); i4 = i3 + np.argmin(shore[i3:])   # maximum regression, maximum flooding
for k, name in ((i1, "fall starts"), (i2, "fall ends"), (i3, "max regression"), (i4, "max flooding"), (-1, "end")):
    print(name, round(ts[k], 3), "R", round(R(ts[k]), 1), "shore km", round(shore[k] / 1e3, 1))
bounds = [0, i1, i2, i3, i4, len(ts) - 1]
names = ["HST", "FSST", "LST", "TST", "HST"]
cols = ["#e9dcc3", "#c9a26a", "#d9b3ab", "#c9d3da", "#e9dcc3"]
fig, (ax, bx) = plt.subplots(2, 1, figsize=(8.6, 6.4), height_ratios=[1, 1.35])
ax.plot(ts[::12], R(ts[::12]), color=INK)
ax.plot(ts[::12], E(ts[::12]) - a, "--", color=BLUE, lw=1.4)
for k0, k1, nm, c in zip(bounds[:-1], bounds[1:], names, cols):
    ax.axvspan(ts[k0], ts[k1], color=c, alpha=0.7, lw=0)
    ax.text((ts[k0] + ts[k1]) / 2, 63, nm, ha="center", fontsize=9)
ax.text(0.79, 44, "relative", ha="right", fontsize=9); ax.text(0.80, -34, "eustatic", color=BLUE, fontsize=9)
ax.set(xlim=(0, 1.08), ylim=(-45, 75), xlabel="time (Myr)", ylabel="sea level (m)")
ax.set_xticks([0, 0.5, 1]); ax.set_yticks([-40, 0, 40])
def thin(x, y, tol=0.6):
    """Drop points that lie on a straight line between their neighbours."""
    if len(x) < 3: return x, y
    d = np.abs(y - np.interp(x, x[[0, -1]], y[[0, -1]])); j = d.argmax()
    if d[j] < tol: return x[[0, -1]], y[[0, -1]]
    xa, ya = thin(x[:j + 1], y[:j + 1], tol); xb, yb = thin(x[j:], y[j:], tol)
    return np.r_[xa, xb[1:]], np.r_[ya, yb[1:]]
w = (X >= -30e3) & (X <= 85e3); km = X[w] / 1e3
for k0, k1, c in zip(bounds[:-1], bounds[1:], cols):
    xa, ya = thin(km, lines[k0][w]); xb, yb = thin(km, lines[k1][w])
    bx.fill(np.r_[xa, xb[::-1]], np.r_[ya, yb[::-1]], color=c, lw=0)
px, py = [], []
for t in np.arange(0.06, 1.08, 0.06):
    k = int(round(t * 200)); y = lines[k][w]
    new = np.where(y - lines[max(k - 12, 0)][w] > 0.05)[0]
    if len(new):
        xx, yy = thin(km[new[0]:new[-1]], y[new[0]:new[-1]])
        px += [*xx, np.nan]; py += [*yy, np.nan]
bx.plot(px, py, color=INK, lw=0.5)
bx.plot(*thin(km, lines[0][w]), color=INK, lw=1); bx.plot(*thin(km, lines[-1][w]), color=INK, lw=1)
bx.plot(*thin(km, lines[i2][w]), color=RED, lw=2.2)
bx.plot(*thin(km, lines[i4][w]), "--", color=BLUE, lw=2)
for x0, y0, nm in ((13.5, -5.5, "HST"), (44, -19, "FSST"), (69.5, -36, "LST"), (-10, 22, "TST"), (-10, 55, "HST")):
    bx.text(x0, y0, nm, ha="center", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=1))
bx.set(xlim=(-30, 85), ylim=(-90, 75), xlabel="distance (km)", ylabel="height (m)")
bx.set_xticks([0, 40, 80]); bx.set_yticks([-80, -40, 0, 40])
fig.tight_layout(); save(fig)
b = bx.get_window_extent(); print("vertical exaggeration", (115e3 / b.width) / (165 / b.height))
