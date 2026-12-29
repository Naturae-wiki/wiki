"""Psychrometric chart at 101.325 kPa with the air-conditioning process of the page. Saturation pressure from IAPWS-IF97 (pip install iapws)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
from iapws import IAPWS97
from scipy.optimize import brentq

def psat(t):
    return IAPWS97(T=t + 273.15, x=0).P * 1e3
def hum(t, phi):  # g/kg
    p = phi * psat(t)
    return 622 * p / (101.325 - p)
def enth(t, w):
    return 1.006 * t + w / 1e3 * (2501 + 1.86 * t)

fig, ax = plt.subplots(figsize=(7, 5.6))
T = np.linspace(0.02, 40, 25)
for phi in (0.2, 0.4, 0.6, 0.8, 1.0):
    y = np.array([hum(t, phi) for t in T])
    ax.plot(T, y, color=INK, lw=2.2 if phi == 1 else 0.9)
    if phi < 1:
        t = {0.2: 38, 0.4: 38, 0.6: 36, 0.8: 31}[phi]
        ax.text(t, hum(t, phi), "%d %%" % (100 * phi), fontsize=10, ha="center", va="center",
                bbox=dict(fc="white", ec="none", pad=1))
for tw in (10, 15, 20, 25):  # constant wet-bulb lines
    ws = hum(tw, 1)
    def f(w, t):
        return enth(t, w) + (ws - w) / 1e3 * 4.186 * tw - enth(tw, ws)
    te = brentq(lambda t: f(0, t), tw, 120)
    te = min(te, 40)
    ax.plot([tw, te], [ws, brentq(f, -30, 60, args=(te,))], color=INK, lw=0.8, ls=":")

o, c = (32, hum(32, 0.6)), (13, hum(13, 0.95))
td = brentq(lambda t: hum(t, 1) - o[1], 1, 32)
tw = 25.55
print(o, c, td)
ax.plot([o[0], td], [o[1]] * 2, color=BLUE, lw=1.6, ls="--")
k = dict(arrowstyle="-|>", lw=2.4, shrinkA=0, shrinkB=0)
ax.annotate("", xy=c, xytext=o, arrowprops=dict(color=BLUE, **k))
ax.annotate("", xy=(20, c[1]), xytext=c, arrowprops=dict(color=RED, **k))
ax.plot([o[0], td, c[0], 20], [o[1], o[1], c[1], c[1]], "o", color=BLUE, ms=5)
ax.text(o[0] + .6, o[1] - .2, "A", color=BLUE, fontsize=13, va="top")
ax.text(c[0] - .4, c[1] + .5, "B", color=BLUE, fontsize=13, ha="right")
ax.text(20.3, c[1] - .3, "C", color=RED, fontsize=13, va="top")
ax.text(td - .4, o[1] + .5, "D", color=BLUE, fontsize=13, ha="right")
ax.text(23.5, 27.5, "saturated air", fontsize=11, ha="right")
ax.set(xlim=(0, 40), ylim=(0, 30), xlabel="dry-bulb temperature (°C)", ylabel="humidity ratio (g per kg of dry air)")
ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 10, 20, 30])
save(fig)
