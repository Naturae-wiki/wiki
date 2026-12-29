"""Warming at each height per kelvin at the surface: undiluted saturated ascent from 300 and 301 K
(RH 0.80, 1010 hPa), uniform warming, and a schematic Arctic profile."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g, R, cp, L, Rv = 9.81, 287.05, 1005, 2.5e6, 461.5
es = lambda T: 611.2 * np.exp(L / Rv * (1 / 273.15 - 1 / T))


def ascent(T, p=1.01e5, H=12000, dz=10):
    e = 0.8 * es(T)
    r, out = 0.622 * e / (p - e), [T]
    for _ in range(H // dz):
        rs = 0.622 * es(T) / (p - es(T))
        G = g / cp if r < rs else g * (1 + L * rs / (R * T)) / (cp + L * L * rs * 0.622 / (R * T * T))
        p *= np.exp(-g * dz / (R * T))
        T -= G * dz
        out.append(T)
    return np.array(out)


d = (ascent(301.0) - ascent(300.0))[::20]
z = np.arange(len(d)) * 0.2
print(d[[0, 10, 25, 30, 50]])
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(d, z, color=RED)
ax.axvline(1, color=INK, ls="--", lw=1.4)
zz = np.linspace(0, 9, 60)
ax.plot(0.45 + 0.55 * np.exp(-zz / 1.5), zz, color=BLUE)
ax.text(2.35, 6.3, "tropics\n(saturated ascent)", color=RED)
ax.text(1.08, 11, "uniform")
ax.text(0.08, 9.3, "Arctic\n(schematic)", color=BLUE)
ax.set(xlabel="warming per kelvin at the surface (K)", ylabel="height (km)", xlim=(0, 4), ylim=(0, 12))
fig.tight_layout()
save(fig)
