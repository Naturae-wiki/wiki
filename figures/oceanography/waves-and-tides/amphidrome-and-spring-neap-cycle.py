import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4), constrained_layout=True, gridspec_kw=dict(width_ratios=[1.15, 1]))
# Left: two equal Kelvin waves in opposite directions in a channel (northern hemisphere)
g, H, f = 9.81, 50.0, 1.195e-4
T = 12.42 * 3600
c = np.sqrt(g * H)
R, k = c / f, 2 * np.pi / (c * T)
x = np.linspace(-240e3, 240e3, 33)
y = np.linspace(-150e3, 150e3, 27)
X, Y = np.meshgrid(x, y)
kx = k * X + np.pi / 2
z = np.exp(-Y / R) * np.exp(1j * kx) + np.exp(Y / R) * np.exp(-1j * kx)  # eta = Re(z exp(-i w t))
amp = np.abs(z) / 2
hour = (np.angle(z) / (2 * np.pi) * 12) % 12
a.contour(X / 1e3, Y / 1e3, amp, levels=[0.25, 0.5, 0.75, 1.0, 1.25], colors=BLUE, linewidths=1, linestyles="--")
r = np.linspace(4e3, 300e3, 90)
for h12 in range(12):
    # follow the line on which high water comes at this hour
    ph = 2 * np.pi * h12 / 12
    # A cos(kx') + i B sin(kx') = |z| e^{i ph}, A = 2cosh(y/R), B = -2 sinh(y/R)
    if h12 % 6 == 0:
        xs = np.linspace(4e3, 240e3, 2) * (-1 if h12 == 0 else 1)
        ys = np.zeros(2)
    elif h12 % 6 == 3:
        ys = np.linspace(4e3, 150e3, 2) * (-1 if h12 == 3 else 1)
        xs = np.zeros(2)
    else:
        xs = np.linspace(3e3, 240e3, 400) * (-1 if np.cos(ph) > 0 else 1)
        ck, sk = np.cos(k * xs + np.pi / 2), np.sin(k * xs + np.pi / 2)
        ys = R * np.arctanh(np.clip(-np.tan(ph) * ck / sk, -0.99, 0.99))
        ok = np.abs(ys) < 150e3
        xs, ys = xs[ok], ys[ok]
        q = np.linspace(0, len(xs) - 1, 14).astype(int)
        xs, ys = xs[q], ys[q]
    a.plot(xs / 1e3, ys / 1e3, color=RED, lw=1.2)
    j = np.argmin(np.abs(np.hypot(xs, ys) - 128e3)) if len(xs) > 2 else 1
    px, py = (xs[j], ys[j]) if len(xs) > 2 else (xs[1] * 128e3 / max(np.hypot(xs[1], ys[1]), 1), ys[1] * 128e3 / max(np.hypot(xs[1], ys[1]), 1))
    a.text(px / 1e3, py / 1e3, str(h12), color=RED, ha="center", va="center", fontsize=9,
           bbox=dict(facecolor="white", edgecolor="none", pad=1))
    # check against the phase of the field
    q = np.exp(-py / R) * np.exp(1j * (k * px + np.pi / 2)) + np.exp(py / R) * np.exp(-1j * (k * px + np.pi / 2))
    print(h12, round((np.angle(q) / (2 * np.pi) * 12) % 12, 2))
a.plot(0, 0, "o", color=INK, ms=5)
for s in (-150, 150):
    a.plot([-240, 240], [s, s], color=OCHRE, lw=4)
a.set(xlabel="along channel (km)", ylabel="across channel (km)", aspect="equal", xlim=(-240, 240), ylim=(-155, 155))
# Right: M2 + S2
days = np.arange(0, 30.01, 0.02)
env = np.sqrt(1.5**2 + 0.5**2 + 2 * 1.5 * 0.5 * np.cos(2 * np.pi * days[::40] / 14.77))
tt = np.arange(0, 30, 0.01)
tide = 1.5 * np.cos(2 * np.pi * tt * 24 / 12.4206) + 0.5 * np.cos(2 * np.pi * tt * 2)
e = np.r_[0, 1 + np.flatnonzero(np.diff(np.sign(np.diff(tide)))), len(tt) - 1]  # high and low waters
b.plot(tt[e], tide[e], color=BLUE, lw=0.8)
b.plot(days[::40], env, color=RED, lw=1.4)
b.plot(days[::40], -env, color=RED, lw=1.4)
b.text(0.6, 2.2, "springs", color=RED)
b.text(7.4, 1.35, "neaps", color=RED, ha="center")
b.text(14.8, 2.2, "springs", color=RED, ha="center")
b.set(xlabel="time (days)", ylabel="height (m)", ylim=(-2.4, 2.6), xlim=(0, 30))
save(fig)
