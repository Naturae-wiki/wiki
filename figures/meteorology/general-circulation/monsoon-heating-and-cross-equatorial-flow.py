"""Left: slab model of land and sea seasonal warming. Right: air crossing the equator."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

w = 2 * np.pi / (365.25 * 86400)
lam, F = 15.0, 100.0
t = np.linspace(0, 365.25, 74)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.8), gridspec_kw=dict(width_ratios=[1.25, 1]))
for C, c, ls, lab in ((3.2e6, RED, "-", "land"), (2.04e8, BLUE, "--", "sea")):
    A, lag = F / np.hypot(lam, w * C), np.arctan2(w * C, lam)
    th = A * np.cos(w * (t - 172) * 86400 - lag)
    a.plot(t, th, color=c, ls=ls)
a.text(172, 7.3, "land", color=RED, ha="center")
a.text(262, 2.6, "sea", color=BLUE, ha="center")
a.axhline(0, color=INK, lw=0.7)
a.axvline(172, color=INK, lw=0.7, ls=":")
a.text(166, -7.4, "June\nsolstice", ha="right", fontsize=9)
a.set_xticks([15, 105, 196, 288], ["Jan", "Apr", "Jul", "Oct"])
a.set_yticks([-5, 0, 5])
a.set_ylim(-8, 9)
a.set_ylabel("departure from annual mean (K)")
# trajectory on the equatorial beta plane: du/dt = f v - r u, dv/dt = P - f u - r v
beta, r = 2.28e-11, 1.0e-5
x, y, u, v = 0.0, -1.67e6, -4.0, 2.0
X, Yl = [x], [y]
dt = 1800.0
n = 0
while y < 1.75e6 and n < 3000:
    P = np.interp(y, [-1.67e6, 0, 1.67e6], [1.0e-4, 1.0e-4, 3.5e-4])
    f = beta * y
    u += dt * (f * v - r * u)
    v += dt * (P - f * u - r * v)
    x += dt * u
    y += dt * v
    n += 1
    if n % 6 == 0:
        X.append(x); Yl.append(y)
print("days", n * dt / 86400, "final u v", u, v)
X, Yl = np.array(X) / 1.112e5, np.array(Yl) / 1.112e5
b.axhline(0, color=INK, lw=0.8, ls="--")
b.plot(X, Yl, color=BLUE)
for lat in (-11, -3, 4, 13):
    j = np.argmin(abs(Yl - lat))
    d = np.array([X[j + 1] - X[j], Yl[j + 1] - Yl[j]])
    d = d / np.hypot(*d) * 1.6
    arrow(b, (X[j], Yl[j]), d, color=BLUE)
xm = X.min()
b.text(X[0] + 1, -13.5, "south-easterly\ntrade wind", fontsize=9.5, va="center")
b.text(xm + 4.5, 1.0, "equator", fontsize=9.5)
b.text(X[-1] - 7, 8.5, "south-westerly\nmonsoon", fontsize=9.5, ha="left", va="center")
b.set_aspect("equal")
b.set_yticks([-15, 0, 15], ["15°S", "0°", "15°N"])
b.set_xticks([])
b.set_xlabel("west to east")
b.set_ylim(-16, 17)
b.set_xlim(xm - 6, X.max() + 9)
fig.subplots_adjust(wspace=0.25)
save(fig)
