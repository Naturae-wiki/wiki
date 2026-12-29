"""Temperature of air that crosses a 3 km range: dry adiabat to the condensation level, saturated
adiabat to the crest with all condensate rained out, dry adiabat down. Start 15 C, dew point 10 C,
1013 hPa (Bolton's formula, 1 m steps). Left: schematic section; right: computed curves.
Used by content/meteorology/clouds-and-precipitation/orographic-precipitation.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

G, CP, RD, RV, LV = 9.81, 1004.0, 287.0, 461.5, 2.501e6
H = 3000


def rs(t, p):
    c = t - 273.15
    e = 6.112 * np.exp(17.67 * c / (c + 243.5))
    return RD / RV * e / (p - e)


r0, t, p, z, lcl, up = rs(283.15, 1013.25), 288.15, 1013.25, 0, None, []
while z <= H:
    r = rs(t, p)
    if lcl is None and r <= r0:
        lcl = z
    up.append((t - 273.15, z / 1000))
    g = G * (1 + LV * r / (RD * t)) / (CP + LV**2 * r / (RV * t * t)) if lcl is not None else G / CP
    p *= np.exp(-G / (RD * t))
    t -= g
    z += 1
up = np.array(up)
top = up[-1, 0]
bottom = top + G / CP * H

fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.9), width_ratios=(1.25, 1), sharey=True)
x = np.linspace(0, 100, 41)
a.fill_between(x, 0, 3 * np.exp(-((x - 52) / 19) ** 2), fc="#cfc6b8", ec=INK, lw=1.2, zorder=4)
zl = lcl / 1000
cx = [21, 19, 22, 26, 29, 33, 38, 44, 50, 55, 58, 58, 55, 52, 28]
cy = [zl, 1.0, 1.35, 1.5, 2.0, 2.5, 3.0, 3.5, 3.75, 3.7, 3.45, 3.15, 3.0, 3.0, zl]
a.fill(cx, cy, fc="#dfe5ea", ec=INK, lw=1, zorder=3)
for q in (22.5, 25, 27.5):
    a.plot([q, q - 1.5], [zl - 0.08, 0.36], color=BLUE, lw=1.2, zorder=5)
arrow(a, (1, 0.25), (16, 0), RED)
arrow(a, (66, 3.0), (16, -1.7), RED)
a.text(2.5, 0.4, "15 °C", color=RED)
a.text(19, zl + 0.2, f"{up[lcl, 0]:.1f} °C ", color=RED, ha="right")
a.text(52, 2.45, f"{top:.1f} °C".replace("-", "\u2212"), color=RED, ha="center", zorder=6, fontsize=9)
a.text(83, 0.35, f"{bottom:.1f} °C", color=RED)
a.text(75, 3.2, "clear, dry", ha="center", fontsize=10)
a.set(xlim=(0, 100), ylim=(0, 4.2), ylabel="height (km)", yticks=(0, 1, 2, 3, 4), xticks=[],
      xlabel="windward          lee")
b.plot(up[:lcl + 1, 0], up[:lcl + 1, 1], color=BLUE)
b.plot(up[lcl::158, 0], up[lcl::158, 1], color=BLUE)
b.plot([top, bottom], [3, 0], color=RED, ls="--")
b.axhline(zl, color=INK, lw=0.8, ls=":")
b.text(-7.5, zl + 0.07, "condensation level", fontsize=9)
b.text(-7, 1.5, "going up", color=BLUE)
b.text(12.5, 1.6, "going down", color=RED)
b.plot([15, bottom], [0, 0], "o", color=INK, ms=5, clip_on=False, zorder=6)
b.set(xlim=(-8, 27), xlabel="air temperature (°C)", xticks=(0, 10, 20))
fig.tight_layout()
save(fig)
print(lcl, top, bottom)
