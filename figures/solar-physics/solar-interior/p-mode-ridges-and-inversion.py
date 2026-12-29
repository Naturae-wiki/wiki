"""Left: frequencies of p-modes against degree, computed for a simplified solar model. Right: the speed of
sound recovered from those frequencies alone with Duvall's law and an Abel integral, against the model.

Used by solar-physics/solar-interior/p-modes-and-helioseismic-inversion. Model: ideal ionised gas, adiabatic
above 0.713 R, below it radiative with opacity proportional to rho^0.5 T^-3.5 plus electron scattering and
proton-proton heating. The three constants P0 were adjusted beforehand so that the Sun's mass, radius and
luminosity and the depth of the convection zone come out right. The oscillation equations are solved with the
perturbation of gravity neglected.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G, M, R, L, KM, AC = 6.674e-11, 1.989e30, 6.957e8, 3.828e26, 1.380649e-23 / 1.66054e-27, 7.5657e-16 * 2.998e8
RB = .713 * R
P0 = np.exp([20.58077081, 49.20730439, -1.10266995])  # adiabat, opacity, heating


def x_h(r): return .71 - .36 * np.exp(-(r / R / .115) ** 2)
def mu(r): return 4 / (3 + 5 * x_h(r) - .017)


def rk4(f, r0, r1, y, n):
    h, out, y, r = (r1 - r0) / n, [(r0, *y)], np.array(y, float), r0
    for _ in range(n):
        k1 = f(r, y); k2 = f(r + h / 2, y + h / 2 * k1); k3 = f(r + h / 2, y + h / 2 * k2); k4 = f(r + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        r += h
        out.append((r, *y))
    return np.array(out)


def outer(r, y):  # y = c^2, m
    return np.array([-2 / 3 * G * y[1] / r**2, 4 * np.pi * r * r * (.6 * max(y[0], 0) / P0[0]) ** 1.5])


def inner(r, y):  # y = P, T, m, L
    P, T, m, l = y
    rho, x, t6 = P * mu(r) / KM / T, x_h(r), T / 1e6
    k = .02 * (1 + x) + P0[1] * rho**.5 * T**-3.5
    e = P0[2] * rho * x * x * t6 ** (-2 / 3) * np.exp(-33.8 * t6 ** (-1 / 3))
    return np.array([-G * m * rho / r**2, -3 * k * rho * l / (16 * np.pi * r * r * AC * T**3),
                     4 * np.pi * r * r * rho, 4 * np.pi * r * r * rho * e])


s1 = rk4(outer, R, RB, [1e6, M], 2000)
w, m = s1[-1, 1:]
rho = (.6 * w / P0[0]) ** 1.5
s2 = rk4(inner, RB, .02 * R, [.6 * rho * w, .6 * w * mu(RB) / KM, m, L], 2000)[1:]
r = np.r_[s1[:, 0], s2[:, 0]][::-1]
c2 = np.r_[s1[:, 1], 5 / 3 * KM * s2[:, 2] / mu(s2[:, 0])][::-1]
rho = np.r_[(.6 * s1[:, 1] / P0[0]) ** 1.5, s2[:, 1] * mu(s2[:, 0]) / KM / s2[:, 2]][::-1]
g = G * np.r_[s1[:, 2], s2[:, 3]][::-1] / r**2
b = np.where(r > RB, 0, -np.gradient(np.log(rho), r) - g / c2)  # N^2 / g
rf = np.linspace(r[0], .9999 * R, 200001)
cf = np.sqrt(np.interp(rf, r, c2))
tau = np.r_[0, np.cumsum(.5 * (1 / cf[1:] + 1 / cf[:-1]) * np.diff(rf))]


def modes(l, n=1500, steps=1200):
    """Frequencies (Hz) between 0.6 and 5 mHz where the pressure perturbation vanishes at the surface."""
    nu = np.linspace(.6e-3, 5e-3, n)
    o2, ll = (2 * np.pi * nu) ** 2, l * (l + 1)
    rt = np.interp(2 * np.pi * 5e-3 / ll**.5, (np.sqrt(c2) / r)[::-1], r[::-1])
    r0 = max(r[0], rt * np.exp(-25 / l))
    q = np.interp(np.linspace(np.interp(r0, rf, tau), tau[-1], 2 * steps + 1), tau, rf)
    C, gg, bb = (np.interp(q, r, a) for a in (c2, g, b))

    def f(i, x, w):
        return -(2 / q[i] - gg[i] / C[i]) * x + (ll / q[i] ** 2 / o2 - 1 / C[i]) * w, (o2 - bb[i] * gg[i]) * x + bb[i] * w
    x, w = np.ones(n), o2 * r0 / l
    for k in range(steps):
        i, h = 2 * k, q[2 * k + 2] - q[2 * k]
        a1 = f(i, x, w); a2 = f(i + 1, x + h / 2 * a1[0], w + h / 2 * a1[1])
        a3 = f(i + 1, x + h / 2 * a2[0], w + h / 2 * a2[1]); a4 = f(i + 2, x + h * a3[0], w + h * a3[1])
        x = x + h / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0])
        w = w + h / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        s = np.abs(x) * 1e3 + np.abs(w)
        x, w = x / s, w / s
    d = w - gg[-1] * x
    j = np.where(d[1:] * d[:-1] < 0)[0]
    return nu[j] - d[j] * (nu[j + 1] - nu[j]) / (d[j + 1] - d[j])


degrees = [1, 2, 3, 5, 8, 12, 16, 20, 26, 32, 40, 50, 60, 75, 90, 105, 120, 140, 160, 180, 200]
ridge = {}  # radial order n -> [(l, frequency)]; n is the integer closest to omega F / pi - 3/4
dt = np.gradient(tau)
for l in degrees:
    for v in modes(l):
        om = 2 * np.pi * v
        phase = om * np.sum(np.sqrt(np.maximum(1 - l * (l + 1) * (cf / rf / om) ** 2, 0)) * dt)
        ridge.setdefault(int(round(phase / np.pi - .75)), []).append((l, v))

# Duvall function and its Abel inversion
data = np.array([(2 * np.pi * v / (l * (l + 1)) ** .5, (n + .75) / 2 / v) for n, q in ridge.items() if n > 0 for l, v in q])
data = data[np.argsort(data[:, 0])]
data = data[data[:, 0] < 4e-3]
u = np.log(data[:, 0] / 5e-4)
fit = np.polynomial.Chebyshev.fit(u, np.log(data[:, 1]), 9)
wmin = data[0, 0]


def w_dF(w):
    y = np.log(np.maximum(w, wmin) / 5e-4)
    v = np.exp(fit(y)) * fit.deriv()(y)
    return v * np.where(w < wmin, w / wmin, 1)  # F grows in proportion to w for shallow waves


th = (np.arange(4000) + .5) / 4000 * np.pi / 2
a = np.array([2e-4, 2.7e-4, 3.5e-4, 4.5e-4, 5.5e-4, 7e-4, 9e-4, 1.15e-3, 1.5e-3, 1.95e-3, 2.4e-3])
rr = np.array([np.exp(-2 * q / np.pi * np.sum(w_dF(q * np.sin(th))) * np.pi / 2 / 4000) for q in a])
cc = a * rr * R / 1e3
true = np.sqrt(np.interp(rr * R, r, c2)) / 1e3
print("scatter of Duvall fit %.4f" % np.std(np.log(data[:, 1]) - fit(u)))
for x_, y_, z_ in zip(rr, cc, true): print("r/R %.3f  inverted %.1f  model %.1f  %+.1f%%" % (x_, y_, z_, 100 * (y_ / z_ - 1)))

if __name__ == "__main__":
    plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
    fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.3))
    for n, v in ridge.items():
        v = np.array(v)
        p.plot(v[:, 0], v[:, 1] * 1e3, color=BLUE if n else INK, lw=1.2, ls="-" if n else ":")
    for n in (0, 1, 2, 4, 7):
        l, v = ridge[n][-1]
        p.text(l + 4, v * 1e3, "n = %d" % n if n else "f", va="center", fontsize=11)
    ll = np.array([1, 66.5])
    p.plot(ll, 4.542e-4 * np.sqrt(ll * (ll + 1)) / 2 / np.pi * 1e3, color=RED, ls="--", lw=2)
    p.text(5, 5.12, "deeper", color=RED, fontsize=11)
    p.text(72, 5.12, "shallower than 0.713 R", color=RED, fontsize=11)
    p.set(xlim=(0, 235), ylim=(0, 5.4), xlabel="degree ℓ", ylabel="frequency (mHz)", xticks=[0, 50, 100, 150, 200])
    x = np.r_[np.linspace(.05, .7, 14), np.linspace(.713, .99, 14)]
    q.plot(x, np.sqrt(np.interp(x * R, r, c2)) / 1e3, color=INK, label="model")
    q.plot(rr, cc, "o", color=RED, ms=6, mfc="none", mew=1.6, label="from frequencies")
    q.axvline(.713, color=INK, lw=1, ls=":")
    q.text(.70, 40, "base of the\nconvection zone", ha="right", fontsize=11)
    q.set(xlim=(0, 1), ylim=(0, 540), xlabel="radius r / R", ylabel="speed of sound (km/s)", xticks=[0, .5, 1])
    q.legend(loc="lower left", bbox_to_anchor=(0, .25), frameon=False)
    fig.tight_layout()
    save(fig)
    for l in (1, 20, 50):
        print(l, {n: round(v * 1e3, 3) for n, qq in ridge.items() for k, v in qq if k == l})
