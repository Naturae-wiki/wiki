import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

G, DT = 9.81, 0.005
# Synthetic ground motion: white noise through a soil filter (2.5 Hz, 60 % damping), high-passed, with an envelope
rng = np.random.default_rng(7)
n = 6000
t = np.arange(n) * DT


def oscillator(ag, T, z, fy=None):
    """Relative displacement and spring force per mass under base acceleration ag (central differences)."""
    w = 2 * np.pi / T
    u, f = np.zeros(len(ag)), np.zeros(len(ag))
    p = 1 / DT**2 + z * w / DT
    q = 1 / DT**2 - z * w / DT
    for i in range(1, len(ag) - 1):
        u[i + 1] = (-ag[i] - f[i] + 2 * u[i] / DT**2 - q * u[i - 1]) / p
        f[i + 1] = f[i] + w**2 * (u[i + 1] - u[i])
        if fy is not None:
            f[i + 1] = min(max(f[i + 1], -fy), fy)
    return u, f


env = np.where(t < 3, (t / 3) ** 2, np.where(t < 11, 1, np.exp(-0.35 * (t - 11))))
fr = np.fft.rfftfreq(n, DT)
r = fr / 2.5
H = (1 + 1.2j * r) / (1 - r**2 + 1.2j * r) * (fr / 0.3) ** 2 / (1 + (fr / 0.3) ** 2) / (1 + (fr / 12) ** 4)
ag = np.fft.irfft(np.fft.rfft(rng.normal(size=n) * env) * H, n)
ag *= 0.30 * G / np.abs(ag).max()

Ts = np.concatenate([np.arange(0.06, 0.60, 0.005), np.arange(0.60, 1.2, 0.02), np.arange(1.2, 4.01, 0.05)])
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.2), height_ratios=[1, 2])
k = 20  # one point each 0.1 s, keeping the largest value of each block
blk = ag[: n // k * k].reshape(-1, k)
v = blk[np.arange(len(blk)), np.abs(blk).argmax(1)] / G
a.plot(np.round(t[: n // k * k : k], 2)[:200], v[:200], color=INK, lw=0.8)
a.set(xlim=(0, 20), ylim=(-0.35, 0.35), xlabel="time (s)", ylabel="ground acc. (g)", yticks=(-0.3, 0, 0.3), xticks=(0, 10, 20))
for z, ls, c in ((0.02, "--", BLUE), (0.05, "-", RED), (0.20, "-.", INK)):
    sa = [(2 * np.pi / T) ** 2 * np.abs(oscillator(ag, T, z)[0]).max() / G for T in Ts]
    b.plot(Ts, sa, ls=ls, color=c, lw=1.6, label=f"ζ = {z:.2f}")
    print(z, "peak", max(sa), Ts[int(np.argmax(sa))], "T->0", sa[0])
for T, z in ((0.5, 0.05), (2.5, 0.05), (2.5, 0.15)):
    d = np.abs(oscillator(ag, T, z)[0]).max()
    print("T", T, "z", z, "Sd mm", 1e3 * d, "Sa g", d * (2 * np.pi / T) ** 2 / G)
    if (T, z) != (2.5, 0.05):
        b.plot(T, d * (2 * np.pi / T) ** 2 / G, "o", color=INK)
for T in (0.5, 1.0):
    w = 2 * np.pi / T
    d = np.abs(oscillator(ag, T, 0.05)[0]).max()
    for R in (2, 4):
        u, f = oscillator(ag, T, 0.05, w**2 * d / R)
        print("inelastic T", T, "R", R, "um mm", 1e3 * np.abs(u).max(), "mu", np.abs(u).max() / (d / R), "elastic mm", 1e3 * d, "permanent", 1e3 * (u[-1] - f[-1] / w**2))
SA1, SA2 = (np.abs(oscillator(ag, T, z)[0]).max() * (2 * np.pi / T) ** 2 / G for T, z in ((0.5, 0.05), (2.5, 0.15)))
b.axhline(0.30, color=INK, lw=0.8, ls=":")
b.text(4, 0.33, "ground peak", ha="right")
b.legend(loc="upper right")
b.set(xlim=(0, 4), ylim=(0, None), xlabel="natural period T (s)", ylabel="$S_a$ (g)", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.5, 1, 1.5))
b.annotate("fixed base", (0.5, SA1), (0.95, 0.95), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.annotate("isolated", (2.5, SA2), (2.9, 0.2), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
fig.tight_layout()
save(fig)
