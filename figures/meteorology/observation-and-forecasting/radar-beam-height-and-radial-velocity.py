import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# (a) beam height for 4/3 Earth radius, 1 degree beam; (b) radial velocity round a scan, uniform wind.
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4))
r = np.linspace(0, 220, 21)
h = lambda e: r * np.sin(np.radians(e)) + r**2 / (2 * 8495)
for e, col in ((0.5, BLUE), (2.5, OCHRE)):
    a.fill_between(r, h(e - 0.5), h(e + 0.5), color=col, alpha=0.25, lw=0)
    a.plot(r, h(e), color=col, lw=2)
a.axhline(3, color=RED, ls="--", lw=1.4)
a.text(4, 3.12, "melting level", color=RED, fontsize=9.5)
a.text(196, 2.45, "0.5°", color=BLUE, fontsize=11)
a.text(112, 6.75, "2.5°", color=OCHRE, fontsize=11)
a.set_xlim(0, 220); a.set_ylim(0, 9)
a.set_xticks([0, 50, 100, 150, 200]); a.set_yticks([0, 3, 6, 9])
a.set_xlabel("distance, km"); a.set_ylabel("height, km")
a.set_title("(a) where the beam looks", fontsize=11)
az = np.linspace(0, 360, 49)
V, frm = 30.0, 240.0                         # wind from 240 degrees
v = -V * np.cos(np.radians(az - frm))        # positive = away from the radar
b.axhline(0, color=INK, lw=0.7)
b.plot(az, v, color=INK, lw=2)
fold = (v + 25) % 50 - 25
m = abs(v) > 25
f2 = np.where(m, fold, np.nan)
b.plot(az, f2, "o", color=RED, ms=4)
for s in (25, -25):
    b.axhline(s, color=BLUE, ls=":", lw=1.4)
b.text(180, 26.2, "+25 m/s", fontsize=9, color=BLUE, ha="left")
b.text(6, -29, "\u221225 m/s", fontsize=9, color=BLUE)
b.text(82, -17.5, "folded", color=RED, fontsize=9.5)
b.text(262, 17, "folded", color=RED, fontsize=9.5)
b.set_xlim(0, 360); b.set_ylim(-36, 36)
b.set_xticks([0, 90, 180, 270, 360], ["N", "E", "S", "W", "N"]); b.set_yticks([-30, 0, 30])
b.set_xlabel("beam direction"); b.set_ylabel("radial velocity (m/s)")
b.set_title("(b) uniform wind, 30 m/s from 240°", fontsize=11)
fig.tight_layout()
save(fig)
# Two decimals are enough for coordinates: keeps the SVG small.
svg = Path(__file__).with_suffix(".svg")
short = lambda m: re.sub(r"-?\d+\.\d{3,}", lambda k: f"{float(k[0]):.2f}", m[0])
text = re.sub(r' (?:d|x|y)="[^"]*"|translate\([^)]*\)', short, svg.read_text())
svg.write_text(re.sub(r"\n +", "\n", re.sub(r"\n *<!--.*?-->", "", text)))
