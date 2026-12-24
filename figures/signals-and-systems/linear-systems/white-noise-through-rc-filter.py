"""Filtered white noise of an RC low-pass: a simulated record, its autocorrelation, its spectrum."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

k, T, R, C = 1.380649e-23, 300, 1e4, 1e-9
tau = R * C                      # 10 microseconds
var = k * T / C                  # V^2
sigma = np.sqrt(var)

# Exact step of the first-order filter driven by white noise.
rng = np.random.default_rng(4)
n, dt = 251, tau / 5
rho = np.exp(-dt / tau)
v = np.empty(n)
v[0] = sigma * rng.standard_normal()
for i in range(1, n):
    v[i] = rho * v[i - 1] + sigma * np.sqrt(1 - rho**2) * rng.standard_normal()

fig = plt.figure(figsize=(7.4, 6), layout="constrained")
g = fig.add_gridspec(2, 2)
a = fig.add_subplot(g[0, :])
a.plot(np.arange(n) * dt * 1e6, v * 1e6, color=BLUE, lw=1.1)
for s in (-1, 1):
    a.axhline(s * sigma * 1e6, color=RED, ls="--", lw=1.4)
a.text(503, sigma * 1e6, "+rms", color=RED, va="center")
a.text(503, -sigma * 1e6, "−rms", color=RED, va="center")
a.set(xlabel="time (µs)", ylabel="output (µV)", xlim=(0, 500))

b = fig.add_subplot(g[1, 0])
t = np.linspace(-50, 50, 81)
b.plot(t, var * np.exp(-abs(t) * 1e-6 / tau) * 1e12, color=BLUE, lw=2)
b.plot([10], [var * np.exp(-1) * 1e12], "o", color=INK, ms=5)
b.annotate("1/e at RC", (10, var * np.exp(-1) * 1e12), xytext=(8, 6),
           textcoords="offset points", color=INK)
b.set(xlabel="lag τ (µs)", ylabel="R(τ) (µV²)", ylim=(0, 4.6), xlim=(-50, 50))

c = fig.add_subplot(g[1, 1])
f = np.logspace(2, 6, 50)
s0 = 2 * k * T * R * 1e18        # nV^2/Hz, two-sided
c.loglog(f, np.full_like(f, s0), "--", color=RED, lw=1.8)
c.loglog(f, s0 / (1 + (2 * np.pi * f * tau) ** 2), color=BLUE, lw=2)
fc = 1 / (2 * np.pi * tau)
c.plot([fc], [s0 / 2], "o", color=INK, ms=5)
c.text(130, s0 * 1.35, "input", color=RED)
c.text(130, s0 * 0.5, "output", color=BLUE)
c.text(fc * 0.9, s0 * 0.3, "half ", color=INK, ha="right")
c.set(xlabel="f (Hz)", ylabel="spectrum (nV²/Hz)", ylim=(1e-2, 300), xlim=(1e2, 1e6))
c.minorticks_off()
save(fig)
