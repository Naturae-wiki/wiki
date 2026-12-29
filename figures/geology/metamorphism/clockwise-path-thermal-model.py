"""Conductive model of thrust doubling of a 35 km crust, held 20 million years, then eroded at 1 mm/yr; path of a rock 10 km below the thrust."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

YR, K, KAP, A, HA, QR = 3.156e7, 2.5, 1e-6, 1e-6, 20e3, 30e-3
H, Z0, WAIT, RATE, RG = 35e3, 10e3, 20.0, 1e-3, 2800 * 9.81

def geotherm(z):
    q0 = QR + A * HA
    return np.where(z < HA, (q0 * z - A * z * z / 2) / K, (q0 * HA - A * HA ** 2 / 2) / K + QR * (z - HA) / K)

dz = 500.0
z = np.arange(0, 150e3 + 1, dz)
T = np.where(z < H, geotherm(z), geotherm(z - H))
Q0 = np.where(z < HA, A, 0) + np.where((z >= H) & (z < H + HA), A, 0)
d, t, er, dt = H + Z0, 0.0, 0.0, 0.4 * dz * dz / KAP
out = [(0, d, float(geotherm(Z0)))]
while d > 1e3:
    v = RATE / YR if t >= WAIT * 1e6 * YR else 0.0
    er += v * dt
    q = np.interp(z + er, z, Q0)
    N = T.copy()
    N[1:-1] += dt * (KAP * (T[2:] - 2 * T[1:-1] + T[:-2]) / dz ** 2 + v * (T[2:] - T[1:-1]) / dz + q[1:-1] * KAP / K)
    N[-1], N[0] = N[-2] + QR / K * dz, 0
    T = N; d -= v * dt; t += dt
    out.append((t / YR / 1e6, d, float(np.interp(d, z, T))))
o = np.array(out)
at = lambda ti: (np.interp(ti, o[:, 0], o[:, 1]), np.interp(ti, o[:, 0], o[:, 2]))
tp = o[o[:, 2].argmax(), 0]
print("peak", tp, at(tp), at(tp)[0] * RG / 1e9)

fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 4.4), gridspec_kw=dict(wspace=0.28, width_ratios=[1.25, 1]))
g = np.linspace(0, 32e3, 22)
a.plot(geotherm(g), g * RG / 1e9, color=INK, lw=1, ls="--")
a.plot([geotherm(10e3), geotherm(10e3)], [10e3 * RG / 1e9, 45e3 * RG / 1e9], color=RED, ls=":", lw=1.8)
s = o[::80]
a.plot(s[:, 2], s[:, 1] * RG / 1e9, color=RED)
for ti, dx, dy, ha in ((0, -10, 0.05, "center"), (5, 0, 0.05, "center"), (20, 14, 0.03, "left"), (30, 14, 0.02, "left"), (40, 16, 0, "left"), (50, 14, -0.05, "left"), (60, 14, -0.05, "left")):
    dd, TT = at(ti)
    a.plot(TT, dd * RG / 1e9, "o", color=INK, ms=4.5)
    a.text(TT + dx, dd * RG / 1e9 + dy, f"{ti}", fontsize=9.5, ha=ha)
dd, TT = at(tp)
a.plot(TT, dd * RG / 1e9, "s", color=RED, ms=7)
a.text(TT + 14, dd * RG / 1e9 - 0.03, "peak T", fontsize=9.5)
a.text(168, 0.8, "thrusting", rotation=90, ha="right", va="center", fontsize=9)
a.annotate("initial\ngeotherm", (float(geotherm(17e3)), 17e3 * RG / 1e9), (330, 0.24), fontsize=9, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7), ha="left", va="center")
a.set(xlim=(0, 620), ylim=(0, 1.4), xlabel="Temperature (°C)", ylabel="Pressure (GPa)", xticks=[0, 200, 400, 600], yticks=[0, 0.4, 0.8, 1.2])
b.plot(s[:, 0], s[:, 2] / s[:, 2].max(), color=RED)
b.plot(s[:, 0], s[:, 1] / 45e3, color=BLUE, ls="--")
b.axvline(tp, color=INK, lw=0.8, ls=":")
b.text(3, 1.03, "pressure", fontsize=10); b.text(3, 0.55, "temperature", fontsize=10); b.text(tp + 1, 0.08, "peak T", fontsize=9.5)
b.set(xlim=(0, 65), ylim=(0, 1.1), xlabel="Time (Myr)", ylabel="Fraction of maximum", xticks=[0, 20, 40, 60], yticks=[0, 0.5, 1])
save(fig)
