"""Model: a sheet of coastal sand left by a sea advancing up a ramp, with time lines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R, s, f, d = 0.1, 0.5, 0.2, 6.0   # rise m/kyr, ramp m/km, sea-floor slope m/km, sand depth limit m
V = R / s                          # shoreline speed, km/kyr
fig, ax = plt.subplots(figsize=(8.6, 4.6))
x = np.array([0.0, 200.0])
# offset of the sand top above the ramp
w = d / f
h = s * w - d
end = 1000.0                       # kyr
xs = V * end
ramp = s * x
top_x = np.array([0, xs - w]); top_z = s * top_x + h
floor = lambda t, xx: R * t + f * (xx - V * t)
ax.fill([0, 200, 200, 0], [0, 100, -12, -12], fc="#cdc6bb", ec="none")
ax.fill([0, xs, top_x[1], 0], [0, R * end, top_z[1], h], fc="#efe0b5", ec=INK, lw=1)
ax.fill([0, top_x[1], 0], [h, top_z[1], floor(end, 0)], fc="#c5d3dc", ec=INK, lw=1)
ax.plot(x, ramp, color=INK, lw=2.2)
for t in (250, 500, 750, 1000):
    ax.plot([0, V * t], [floor(t, 0), R * t], color=RED, ls="--", lw=1.7)
    ax.text(V * t, R * t - 1.5, f"{t}", color=RED, ha="left", va="top")
ax.text(196, 4, "red dashed: sea floor at the time\nshown, in thousands of years", color=RED, va="bottom", ha="right")
for px, n in ((10, "A"), (160, "B")):
    z = s * px
    up = floor(end, px)
    ax.plot([px, px], [z - 3, up], color=BLUE, lw=3)
    ax.text(px, up + 2.5, n, color=BLUE, weight="bold", ha="center", fontsize=13)
ax.text(150, 40, "older rock", fontsize=12)
ax.text(40, 45, "Mudstone", fontsize=12, ha="center", va="center")
ax.annotate("Sandstone (9 m)", xy=(100, 55), xytext=(60, 88), fontsize=12, arrowprops=dict(arrowstyle="-", color=INK))
ax.set_xlim(0, 204); ax.set_ylim(-12, 104)
ax.set_xlabel("distance towards the land (km)"); ax.set_ylabel("height (m)")
ax.set_xticks([0, 50, 100, 150, 200]); ax.set_yticks([0, 50, 100])
fig.tight_layout()
save(fig)
