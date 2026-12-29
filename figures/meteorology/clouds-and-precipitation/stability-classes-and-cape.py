"""Left: temperature against height near a point at 15 degC, 850 hPa, with dry and saturated adiabats.
Right: an invented sounding (mixed layer to 1 km, 1 K inversion to 1.3 km, 7 K/km to 12 km, isothermal
above; mixing ratio constant in the mixed layer, then 50 per cent humidity) and a surface parcel at
30 degC with dew point 20 degC, 1000 hPa. Pseudoadiabatic ascent, virtual temperature in the buoyancy.
Prints LCL, LFC, EL, CIN, CAPE. Used by
content/meteorology/clouds-and-precipitation/atmospheric-stability-and-convection.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

G, CP, R, RV, LV = 9.81, 1004.0, 287.0, 461.5, 2.5e6
EPS = R / RV


def rs(t, p):
    e = 611.2 * np.exp(17.67 * (t - 273.15) / (t - 29.65))
    return EPS * e / (p - e)


def gamma_s(t, p):
    q = rs(t, p)
    return G * (1 + LV * q / (R * t)) / (CP + LV**2 * q / (RV * t * t))


def tv(t, r):
    return t * (1 + r / EPS) / (1 + r)


def environment(z):
    t = 303.15 - G / CP * min(z, 1000)
    if z > 1000:
        t += min((z - 1000) / 300, 1)
    return t - 0.007 * max(min(z, 12000) - 1300, 0)


def ascent(dew, virtual=True, dz=5):
    p, t, r = 1e5, 303.15, rs(dew + 273.15, 1e5)
    rows, lcl = [], None
    for i in range(int(16000 / dz)):
        z, te = i * dz, environment(i * dz)
        re = r if z <= 1000 else min(r, 0.5 * rs(te, p))
        if lcl is None and rs(t, p) <= r:
            lcl = z
        rp = r if lcl is None else rs(t, p)
        a, b = (tv(t, rp), tv(te, re)) if virtual else (t, te)
        rows.append((z, p, t, te, G * (a - b) / b))
        t -= (G / CP if lcl is None else gamma_s(t, p)) * dz
        p *= np.exp(-G * dz / (R * tv(te, re)))
    o = np.array(rows)
    up = np.where((o[:, 4] > 0) & (o[:, 0] > max(lcl, 1000)))[0]
    el = up[-1]
    neg = np.where((o[:el, 4] <= 0) & (o[:el, 0] > max(lcl, 1000)))[0]
    lfc = max(up[0], neg[-1] + 1 if len(neg) else 0)  # above the last layer of negative buoyancy
    cin = -np.minimum(o[:lfc, 4], 0).sum() * dz
    cape = np.maximum(o[lfc:el, 4], 0).sum() * dz
    return o, lcl, o[lfc, 0], o[el, 0], cin, cape


for dew in (18, 20, 22):
    for v in (True, False):
        o, *res = ascent(dew, v)
        k = np.argmin(abs(o[:, 1] - 5e4))
        print(dew, "virtual" if v else "plain", [round(x) for x in res], "wmax", round((2 * res[-1]) ** 0.5, 1),
              "wcin", round((2 * res[-2]) ** 0.5, 1), "LI", round(o[k, 3] - o[k, 2], 1), "max dT", round((o[:, 2] - o[:, 3]).max(), 1))

fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.7), gridspec_kw={"width_ratios": [1, 1.25]})
gs = gamma_s(288.15, 85000) * 1000
print("saturated rate at 15 degC, 850 hPa", gs)
a.plot([15, 15 - 9.77], [0, 1], color=INK, lw=2.4)
a.plot([15, 15 - gs], [0, 1], color=INK, lw=2.4, ls=(0, (6, 2)))
for rate, c, s in ((11.8, RED, "A"), (7.2, OCHRE, "B"), (2.0, BLUE, "C")):
    a.plot([15, 15 - rate], [0, 1], color=c, lw=1.8, ls=(0, (1, 1.2)))
    a.text(15 - rate, 1.03, s, ha="center", color=c)
a.text(15 - 9.77, 1.03, "dry\nadiabat", ha="center")
a.text(15 - gs - 0.1, 1.03, "saturated\nadiabat", ha="center")
a.text(2, 0.32, "A unstable", color=RED)
a.text(2, 0.22, "B conditional", color=OCHRE)
a.text(2, 0.12, "C stable", color=BLUE)
a.set(xlim=(1.5, 16), ylim=(0, 1.2), xlabel="temperature (°C)", ylabel="height (km)",
      xticks=[5, 10, 15], yticks=[0, 0.5, 1])
o, lcl, lfc, el, cin, cape = ascent(20)
z = o[:, 0] / 1000
keep = np.unique(np.concatenate([np.arange(0, len(z), 120), np.searchsorted(z * 1000, [1000, 1300, lcl, lfc, el, 12000])]))
keep = keep[z[keep] <= 14]
b.plot(o[keep, 3] - 273.15, z[keep], color=INK, ls=(0, (5, 2)), lw=1.8)
b.plot(o[keep, 2] - 273.15, z[keep], color=RED)
m = keep[(o[keep, 0] >= lfc) & (o[keep, 0] <= el)]
b.fill_betweenx(z[m], o[m, 3] - 273.15, o[m, 2] - 273.15, color=RED, alpha=0.18, lw=0)
for h, s in ((lcl, "LCL"), (lfc, "LFC"), (el, "EL")):
    b.plot([-62, 32], [h / 1000] * 2, color=INK, lw=0.7, ls=":")
    b.text(33, h / 1000, f"{s} {h / 1000:.1f}", va="center")
b.text(-13, 9.2, "CAPE", color=RED)
b.annotate("", xy=(-28.5, 8), xytext=(-14, 9.2), arrowprops=dict(arrowstyle="-", color=RED, lw=0.9))
b.text(-4, 6.6, "parcel", color=RED)
b.text(-22, 4.2, "air", ha="right", va="center")
b.set(xlim=(-62, 32), ylim=(0, 14), xlabel="temperature (°C)", ylabel="height (km)",
      xticks=[-60, -30, 0, 30], yticks=[0, 6, 12])
fig.tight_layout(w_pad=2)
save(fig)
