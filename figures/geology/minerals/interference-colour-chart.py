"""Michel-Levy chart computed from crossed-polariser transmission and CIE colour matching functions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, save

lam = np.arange(390.0, 731.0, 5.0)


def g(m, s1, s2):
    return np.exp(-0.5 * ((lam - m) / np.where(lam < m, s1, s2)) ** 2)


# analytic fits of Wyman, Sloan and Shirley (2013) to the CIE 1931 functions
xbar = 1.056 * g(599.8, 37.9, 31.0) + 0.362 * g(442.0, 16.0, 26.7) - 0.065 * g(501.1, 20.4, 26.2)
ybar = 0.821 * g(568.8, 46.9, 40.5) + 0.286 * g(530.9, 16.3, 31.1)
zbar = 1.217 * g(437.0, 11.8, 36.0) + 0.681 * g(459.0, 26.0, 13.8)
M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
white = np.array([xbar.sum(), ybar.sum(), zbar.sum()])
D65 = np.array([0.9505, 1.0, 1.089])


def colour(R):
    T = np.sin(np.pi * R / lam) ** 2
    xyz = np.array([(T * xbar).sum(), (T * ybar).sum(), (T * zbar).sum()]) / white * D65
    rgb = np.clip(M @ xyz, 0, 1)
    return np.where(rgb < 0.0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - 0.055)


RMAX, TMAX = 1650, 50
if __name__ == "__main__":
    strip = np.array([[colour(R) for R in np.linspace(0, RMAX, 420)]])
    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    ax.imshow(strip, extent=(0, RMAX, 0, TMAX), aspect="auto", origin="lower", interpolation="nearest")
    lab = dict(fontsize=9.5, color=INK, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    for dn, name, t in [(0.009, "quartz 0.009", 43), (0.018, "0.018", 43), (0.040, "olivine 0.040", 37)]:
        tt = min(TMAX, RMAX / dn / 1000)
        for w, c in ((3.4, "white"), (1.5, INK)):
            ax.plot([0, dn * tt * 1000], [0, tt], color=c, lw=w)
        ax.text(dn * t * 1000, t, name, ha="center", va="center", **lab)
        ax.plot(dn * 30000, 30, "o", color=INK, mec="white", ms=7)
    tt = RMAX / 172
    for w, c in ((3.4, "white"), (1.5, INK)):
        ax.plot([0, RMAX], [0, tt], color=c, lw=w)
    ax.text(1330, 0.172 ** -1 * 1.33 - 0.2, "calcite 0.172", ha="center", va="center", **lab)
    ax.axhline(30, color="white", lw=2.6)
    ax.axhline(30, color=INK, lw=1.2, ls="--")
    for k in (550, 1100):
        ax.axvline(k, color="white", lw=2.2)
        ax.axvline(k, color=INK, lw=0.9)
    for k, n in ((0, "first order"), (550, "second order"), (1100, "third order")):
        ax.text(k + 275, TMAX + 1, n, ha="center", va="bottom", fontsize=10)
    ax.set_xlim(0, RMAX)
    ax.set_ylim(0, TMAX)
    ax.set_xticks([0, 550, 1100, 1650])
    ax.set_yticks([0, 10, 20, 30, 40, 50])
    ax.set_xlabel("path difference (nm)")
    ax.set_ylabel("thickness (µm)")
    save(fig)
