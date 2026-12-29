"""Convection zone of the Sun, for solar-physics/solar-interior/solar-convection-zone.

Left: the gradient radiation would need, for an opacity proportional to rho*T^-3.5 and fixed so that it
equals 0.4 at r = 0.71 R, integrated inwards (radiative) and followed outwards along the adiabat.
Right: speed and superadiabaticity from mixing-length theory (mixing length = one scale height)
along the same adiabat, with 200 kg/m3 at the base.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, RED, BLUE, INK, save

G, M, R, L = 6.674e-11, 1.989e30, 6.957e8, 3.828e26
Rg = 1.3807e-23 / (0.6 * 1.6605e-27)
xb = 0.71
T = lambda x: 0.4 * G * M / (Rg * R) * (1 / x - 1)
Tb, rb = T(xb), 200.0

# inwards: dT/dr = grad * T/P dP/dr, with grad = 0.4 (L/Lb)(kappa P / T^4)(M/m)
n = 4000
xs = np.linspace(xb, 0.35, n)
h = (xs[1] - xs[0]) * R
Ti, P, m, grad = Tb, rb * Rg * Tb, M, []
for x in xs:
    rho = P / (Rg * Ti)
    gr = 0.4 * (rho / rb) * (P / (rb * Rg * Tb)) * (Ti / Tb) ** -7.5 * M / m
    grad.append(gr)
    dP = -G * m * rho / (x * R) ** 2 * h
    Ti += gr * Ti / P * dP
    P += dP
    m += 4 * np.pi * (x * R) ** 2 * rho * h
xo = np.linspace(xb, 0.95, 40)
xc = np.linspace(xb, 0.97, 40)
F = L / (4 * np.pi * (xc * R) ** 2)
q = Rg * T(xc)
rho = rb * (T(xc) / Tb) ** 1.5
d = (F * 4 * 2 ** 0.5 / (rho * 2.5 * q ** 1.5)) ** (2 / 3)
v = (q * d / 8) ** 0.5
print("inner gradient", grad[-1], "T", Ti, "m/M", m / M, "v, d at base", v[0], d[0], "top", v[-1], d[-1])

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9))
a.axvspan(xb, 1, color="#f0e3cc", lw=0)
a.semilogy(xs[::160], grad[::160], color=RED)
a.semilogy(xo, 0.4 * (T(xo) / Tb) ** -3.5, color=RED)
a.semilogy([0.35, 1], [0.4, 0.4], "--", color=BLUE)
a.set(xlim=(0.35, 1), ylim=(0.1, 1000), xlabel="r / R", ylabel="d ln T / d ln P",
      xticks=[0.4, 0.6, 0.8, 1.0], yticks=[0.1, 1, 10, 100, 1000])
a.set_yticklabels(["0.1", "1", "10", "100", "1000"])
a.text(0.80, 45, "needed by\nradiation", color=RED, ha="right", va="center")
a.text(0.86, 0.23, "adiabatic, 0.4", color=BLUE, ha="center")
a.text(0.53, 1.0, "stable", ha="center")
a.text(0.915, 1.0, "convects", ha="center")
b.semilogy(xc, v, color=INK)
b.semilogy(xc, d, "--", color=RED)
b.set(xlim=(0.7, 0.98), ylim=(1e-7, 1e3), xlabel="r / R", xticks=[0.7, 0.8, 0.9], yticks=[1e-6, 1e-4, 1e-2, 1, 100])
b.text(0.72, 250, "speed v (m/s)", ha="left", color=INK)
b.text(0.76, 2e-5, "excess δ", ha="left", color=RED)
for ax in (a, b):
    ax.minorticks_off()
fig.tight_layout(w_pad=2)
save(fig)
