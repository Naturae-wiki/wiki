"""A skew-T log-p diagram with the page's worked example.

Background lines: isotherms (thin, skewed to the right at close to 45 degrees), dry adiabats (dashed) and saturated
adiabats (dotted), computed from Poisson's law and a step-by-step saturated lapse rate with
Bolton's saturation vapour pressure. The parcel starts at 1000 hPa with temperature 25 C and
dew point 15 C; its dry adiabat and the line of constant mixing ratio through the dew point
meet at the lifting condensation level (computed here, about 863 hPa and 12.7 C), above which it follows
the saturated adiabat. Used by content/meteorology/clouds-and-precipitation/thermodynamic-diagrams.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

GR = "#8a837c"
BB = dict(fc="white", ec="none", pad=1)
Rd, cp, Lv, eps = 287.0, 1004.0, 2.5e6, 0.622
K = 40.0  # skew in degrees C per unit of ln(1000/p)


def X(T, p):
    return T + K * np.log(1000.0 / p)


def es(T):
    return 611.2 * np.exp(17.67 * T / (T + 243.5))


def rs(T, p):
    e = es(T)
    return eps * e / (p * 100 - e)


def moist(T0, p0, p1, n=200):
    ps = np.linspace(p0, p1, n)
    T = [T0]
    for a, b in zip(ps[:-1], ps[1:]):
        t = T[-1] + 273.15
        r = rs(T[-1], a)
        g = (Rd * t / (a * 100)) * (1 + Lv * r / (Rd * t)) / (cp + Lv**2 * r * eps / (Rd * t**2))
        T.append(T[-1] + g * (b - a) * 100)
    T = np.array(T)
    return np.r_[ps[::25], ps[-1]], np.r_[T[::25], T[-1]]


fig, ax = plt.subplots(figsize=(6.4, 5.2))
p = np.linspace(1050, 400, 9)
for T in range(-60, 50, 10):
    ax.plot(X(T, p), p, color=GR, lw=0.6)
for T, pl in ((-30, 460), (-20, 560), (-10, 610), (0, 540), (10, 625), (20, 760), (30, 790)):
    ax.text(X(T, pl), pl, f"{T}°".replace("-", "−"), fontsize=10, color=GR, ha="center", va="center", bbox=BB)
for th in range(260, 371, 15):
    T = th * (p / 1000) ** (Rd / cp) - 273.15
    ax.plot(X(T, p), p, color=GR, lw=0.8, ls="--")
for T0 in (0, 10, 20, 30):
    ps, T = moist(T0, 1000, 400)
    ax.plot(X(T, ps), ps, color=GR, lw=0.9, ls=":")
# parcel: dry adiabat to LCL
T0, Td0 = 25.0, 15.0
r0 = rs(Td0, 1000)
pp = np.linspace(1000, 600, 4001)
Tdry = (T0 + 273.15) * (pp / 1000) ** (Rd / cp) - 273.15
e = r0 * pp * 100 / (eps + r0)
Tdew = 243.5 * np.log(e / 611.2) / (17.67 - np.log(e / 611.2))
i = np.argmin(abs(Tdry - Tdew))
plcl, Tlcl = pp[i], Tdry[i]
ax.plot(X(Tdry[:i + 1:50], pp[:i + 1:50]), pp[:i + 1:50], color=RED, lw=2.2)
ax.plot(X(Tdew[:i + 1:50], pp[:i + 1:50]), pp[:i + 1:50], color=BLUE, lw=2.2, ls="--")
ps, T = moist(Tlcl, plcl, 450)
ax.plot(X(T, ps), ps, color=RED, lw=2.2)
ax.plot([X(Tlcl, plcl)], [plcl], "o", color=INK, ms=6)
ax.text(X(Tlcl, plcl) + 3, plcl, f"LCL {plcl:.0f} hPa", fontsize=12, va="center", bbox=BB)
ax.text(X(T0, 1000) + 1, 985, "T = 25 °C", fontsize=12, color=RED, bbox=BB)
ax.text(X(Td0, 1000) - 1, 985, "dew point 15 °C", fontsize=12, color=BLUE, ha="right", bbox=BB)
ax.text(X(T[-1], 450) + 2, 450, "parcel", fontsize=12, color=RED, bbox=BB)
ax.set_yscale("log")
ax.set_ylim(1050, 400)
ax.set_xlim(-10, 50)
ax.set_yticks([1000, 850, 700, 500, 400])
ax.set_yticklabels(["1000", "850", "700", "500", "400"])
ax.minorticks_off()
ax.set_xticks([-10, 10, 30, 50])
ax.set_xlabel("temperature at 1000 hPa (°C)")
ax.set_ylabel("pressure (hPa)")
print(round(plcl), round(Tlcl, 1))
save(fig)
