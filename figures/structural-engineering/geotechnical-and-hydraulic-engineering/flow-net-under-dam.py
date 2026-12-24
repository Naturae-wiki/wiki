import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Exact flow net under a flat impervious base (width B) on a layer of thickness T:
# zeta = tanh(pi z / 2T) = m sn(w, m), with w = u - iv in a rectangle 2K by K'.
B, T, H = 13.0, 8.0, 5.0


def sncndn(u, k):
    """Jacobi functions of modulus k by the arithmetic-geometric mean."""
    a, c = [1.0], [k]
    b = np.sqrt(1 - k * k)
    while abs(c[-1]) > 1e-14:
        a_, b_ = (a[-1] + b) / 2, np.sqrt(a[-1] * b)
        c.append((a[-1] - b) / 2)
        a.append(a_)
        b = b_
    n = len(a) - 1
    p = 2**n * a[n] * np.asarray(u, float)
    for i in range(n, 0, -1):
        p = (p + np.arcsin(c[i] / a[i] * np.sin(p))) / 2
    s = np.sin(p)
    return s, np.cos(p), np.sqrt(1 - (k * s) ** 2)


def quarter(k):
    a, b = 1.0, np.sqrt(1 - k * k)
    while abs(a - b) > 1e-14:
        a, b = (a + b) / 2, np.sqrt(a * b)
    return np.pi / (2 * a)


m = np.tanh(np.pi * B / (4 * T))
mp = np.sqrt(1 - m * m)
K, Kp = quarter(m), quarter(mp)


def pos(u, v):
    s, c, d = sncndn(u, m)
    s1, c1, d1 = sncndn(v, mp)
    sn = (s * d1 - 1j * c * d * s1 * c1) / (c1**2 + (m * s * s1) ** 2)
    return 2 * T / np.pi * np.arctanh(m * sn)


fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 6.4), sharex=True, height_ratios=[1.75, 1])
e = 1e-6
for j in range(1, 10):  # equipotentials
    z = pos(-K + 2 * K * j / 10, np.linspace(e, Kp - e, 14))
    a.plot(z.real, z.imag, "--", color=RED, lw=1.2)
for j in range(1, 4):  # flow lines
    u = K * np.sin(np.linspace(-np.pi / 2 + 1e-4, np.pi / 2 - 1e-4, 32))
    z = pos(u, Kp * j / 4)
    a.plot(z.real, z.imag, color=BLUE)
    z0 = pos(np.array([-0.05, 0.05]), Kp * j / 4)
    a.annotate("", (z0[1].real, z0[1].imag), (z0[0].real, z0[0].imag), arrowprops=dict(arrowstyle="-|>", color=BLUE))
a.fill([-B / 2, B / 2, B / 2 - 4.5, -B / 2 + 1], [0, 0, 7, 7], facecolor="0.85", edgecolor=INK)
a.plot([-16, -B / 2 + 5 / 7], [5, 5], color=BLUE, lw=1.2)
a.plot([-16, -B / 2], [0, 0], color=INK)
a.plot([B / 2, 16], [0, 0], color=INK)
a.fill_between([-16, 16], -T - 0.7, -T, facecolor="0.6", edgecolor=INK)
a.annotate("", (-14, 5), (-14, 0), arrowprops=dict(arrowstyle="<->", color=INK))
a.text(-13.6, 2.2, "H = 5 m")
a.text(-1, 3, "dam", ha="center")
a.text(11.3, 0.5, "h = 0", ha="center")
a.set(xlim=(-16, 16), ylim=(-T - 0.7, 7.6), ylabel="height (m)")
a.set_aspect("equal")
u = K * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 31))
xb = 2 * T / np.pi * np.arctanh(m * sncndn(u, m)[0])
hb = H * (K - u) / (2 * K)
b.fill_between(xb, hb, color=RED, alpha=0.15)
b.plot(xb, hb, color=RED)
b.plot([-B / 2, B / 2], [H, 0], ":", color=INK)
b.set(ylim=(0, 5.5), xlabel="distance x (m)", ylabel="uplift head (m)")
a.set(yticks=(-8, -4, 0, 4))
b.set(yticks=(0, 2.5, 5), xticks=(-10, 0, 10))
fig.tight_layout()
fig.canvas.draw()
pa, pb = a.get_position(), b.get_position()
b.set_position([pa.x0, pb.y0, pa.width, pb.height])
save(fig)
print("K'/2K", Kp / (2 * K), "check", xb[0], xb[-1])
for x in (-3.25, 0, 3.25):
    print(x, np.interp(x, xb, hb))
