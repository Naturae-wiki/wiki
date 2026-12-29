import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Module: 60 cells in series, explicit single-diode model with series resistance, ideality factor 1
KB_E = 8.617333e-5
NS, IL0, VOC0, RS, T0, EG = 60, 10.0, 41.0, 0.35, 298.15, 1.2
I00 = IL0 / np.expm1(VOC0 / (NS * KB_E * T0))


def curve(g, tc, n=400):
    T = tc + 273.15
    vt = KB_E * T
    i0 = I00 * (T / T0) ** 3 * np.exp(EG / KB_E * (1 / T0 - 1 / T))
    il = IL0 * g / 1000 * (1 + 0.0005 * (tc - 25))
    i = il * (1 - np.linspace(0, 1, n) ** 3)[::-1]
    v = NS * vt * np.log((il - i) / i0 + 1) - i * RS
    k = v >= 0
    return v[k], i[k], il


if __name__ == "__main__":
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    for g, tc, col, ls in ((1000, 25, INK, "-"), (500, 25, BLUE, "-."), (200, 25, GREEN, ":"), (1000, 65, RED, "--")):
        v, i, il = curve(g, tc)
        m = int((v * i).argmax())
        print(g, tc, "Voc", v.max(), "Vmp", v[m], "Imp", i[m], "P", v[m] * i[m], "FF", v[m] * i[m] / v.max() / il)
        s = slice(None, None, 12)
        vv, ii = np.r_[0, v[s][::-1], v.max()], np.r_[il, i[s][::-1], 0]
        o = np.argsort(vv, kind="stable")
        a1.plot(vv[o], ii[o], color=col, ls=ls)
        a2.plot(vv[o], (vv * ii)[o], color=col, ls=ls)
        a1.plot(v[m], i[m], "o", color=col, ms=5)
        a2.plot(v[m], v[m] * i[m], "o", color=col, ms=5)
    for x, y, t, c in ((2, 9.2, "1000 W/m², 25 °C", INK), (2, 10.5, "1000 W/m², 65 °C", RED), (2, 5.35, "500 W/m², 25 °C", BLUE),
                       (2, 2.35, "200 W/m², 25 °C", GREEN)):
        a1.text(x, y, t, color=c, fontsize=10)
    a1.set(xlim=(0, 46), ylim=(0, 11.5), xticks=[0, 20, 40], yticks=[0, 5, 10], xlabel="voltage (V)", ylabel="current (A)", title="Current")
    a2.set(xlim=(0, 46), ylim=(0, 370), xticks=[0, 20, 40], yticks=[0, 100, 200, 300], xlabel="voltage (V)", ylabel="power (W)", title="Power")
    fig.tight_layout()
    save(fig)
