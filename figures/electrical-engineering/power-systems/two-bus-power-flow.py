"""Two-bus system: diagram, voltage against load, convergence of two methods."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import tan, acos
R, X, b = .01875, .2046875, .10976
y = 1 / (R + 1j * X); Y = np.array([[y + 1j * b, -y], [-y, y + 1j * b]]); Vs, tf = 1.0825, tan(acos(.95))

# voltage curve: |V|^2 from |Vs|^2 = |V + z(I_series)|^2, a quadratic in u = V^2
P = np.concatenate([np.linspace(0, 1.4, 24), 1.4 + np.linspace(0, .6, 6001)])
# series branch receives P + j(Q - b u): Vs^2 u = u^2 + 2u(RP + X(Q-bu)) + (R^2+X^2)(P^2+(Q-bu)^2)
Q = tf * P; z2 = R * R + X * X
A = 1 - 2 * X * b + z2 * b * b; B = 2 * (R * P + X * Q) - 2 * z2 * Q * b - Vs**2; C = z2 * (P**2 + Q**2)
disc = B * B - 4 * A * C; ok = disc >= 0; P, B, disc = P[ok], B[ok], disc[ok]
hi, lo = np.sqrt((-B + np.sqrt(disc)) / 2 / A), np.sqrt((-B - np.sqrt(disc)) / 2 / A)
sel = np.unique(np.r_[np.arange(0, 24, 2), np.arange(24, len(P), max(1, len(P) // 25)), np.arange(len(P) - 40, len(P), 8), len(P) - 1])
print("max P", P[-1], "V there", hi[-1], "at P=1", np.interp(1, P, hi), np.interp(1, P, lo), "no load", hi[0])

S = -1 - 1j * tf


def mism(v):
    s = v * np.conj(Y[1, 0] * Vs + Y[1, 1] * v); m = S - s
    return max(abs(m.real), abs(m.imag)), m, s


gs_, nr = [mism(1 + 0j)[0]], [mism(1 + 0j)[0]]
v = 1 + 0j
for _ in range(10):
    v = (np.conj(S / v) - Y[1, 0] * Vs) / Y[1, 1]; gs_.append(mism(v)[0])
V, t = 1., 0.; G2, B2 = Y[1, 1].real, Y[1, 1].imag
for _ in range(4):
    _, m, s = mism(V * np.exp(1j * t))
    J = np.array([[-s.imag - B2 * V * V, s.real / V + G2 * V], [s.real - G2 * V * V, s.imag / V - B2 * V]])
    dt, dv = np.linalg.solve(J, [m.real, m.imag]); t += dt; V += dv; nr.append(mism(V * np.exp(1j * t))[0])
print(nr, gs_)

fig = plt.figure(figsize=(8.4, 5.6)); g = fig.add_gridspec(2, 2, height_ratios=[1, 2], hspace=.3, wspace=.36)
d = fig.add_subplot(g[0, :])
d.add_patch(plt.Circle((.3, 0), .3, fill=False, ec=INK, lw=1.5)); d.text(.3, 0, "~", ha="center", va="center", fontsize=14)
d.plot([.6, 1.4], [0, 0], color=INK); d.plot([1.4, 1.4], [-.6, .6], color=INK, lw=4); d.plot([6.4, 6.4], [-.6, .6], color=INK, lw=4)
d.plot([1.4, 2.9], [0, 0], color=INK); d.plot([4.9, 6.4], [0, 0], color=INK); d.add_patch(plt.Rectangle((2.9, -.2), 2, .4, fill=False, ec=INK, lw=1.5))
d.text(3.9, .32, "0.01875 + j0.2047", ha="center", fontsize=9)
w = []
for x in (2.2, 5.6):
    w += [(x, 0), (x, -.42), (None, None), (x - .2, -.42), (x + .2, -.42), (None, None), (x - .2, -.54), (x + .2, -.54), (None, None), (x, -.54), (x, -.85), (None, None), (x - .2, -.85), (x + .2, -.85), (None, None)]
d.plot(*zip(*[(np.nan, np.nan) if p[0] is None else p for p in w]), color=INK)
d.text(3.9, -.62, "each: j0.1098", ha="center", fontsize=9)
arrow(d, (6.4, 0), (1, 0), color=RED); d.text(7.5, 0, "load\n1 + j0.3287", va="center", color=RED, fontsize=9)
d.text(1.4, .72, "bus 1 (slack)\n1.0825 at 0°", ha="center", fontsize=9); d.text(6.4, .72, "bus 2 (PQ)", ha="center", fontsize=9)
d.set_xlim(-.2, 9); d.set_ylim(-1, 1.35); bare(d)
a = fig.add_subplot(g[1, 0]); a.plot(P[sel], hi[sel], color=BLUE, lw=2); a.plot(P[sel], lo[sel], color=RED, lw=2, ls="--")
a.plot([1, 1], [np.interp(1, P, hi), np.interp(1, P, lo)], "o", color=INK, ms=5); a.axvline(1, color=INK, lw=.6, ls=":")
a.text(.12, .93, "normal", color=BLUE, fontsize=9); a.text(.05, .3, "low voltage", color=RED, fontsize=9)
a.set_xlim(0, 2); a.set_ylim(0, 1.2); a.set_xlabel("load power (p.u.)"); a.set_ylabel("voltage (p.u.)")
a.set_xticks([0, 1, 2]); a.set_yticks([0, .5, 1], ["0", "0.5", "1"])
c = fig.add_subplot(g[1, 1]); c.semilogy(range(5), nr, "o-", color=BLUE, lw=1.8); c.semilogy(range(11), gs_, "s--", color=RED, lw=1.5, ms=5)
c.text(3.9, 1e-11, "Newton", color=BLUE, fontsize=9); c.text(6.6, 1e-4, "Gauss-Seidel", color=RED, fontsize=9)
c.set_yticks([1, 1e-6, 1e-12]); c.minorticks_off(); c.set_ylim(1e-14, 10); c.set_xticks([0, 5, 10]); c.set_xlabel("iteration"); c.set_ylabel("mismatch (p.u.)")
save(fig)
