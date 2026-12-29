import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b, c) = plt.subplots(1, 3, figsize=(10.2, 3.7))
lat = np.radians(45); s = np.radians(20)
H = np.radians(np.linspace(-90, 90, 25))
up, south = np.cos(lat) * np.cos(H), np.sin(lat) * np.cos(H)   # Sun's direction at equinox
for t, sg, ls, col in (("south-facing", 1, "-", RED), ("flat", 0, "--", INK), ("north-facing", -1, "-.", BLUE)):
    y = np.clip(up * np.cos(sg * s) + south * np.sin(sg * s), 0, None)
    a.plot(12 + np.degrees(H) / 15, y, color=col, ls=ls); a.text(12, y.max() + .03, t, ha="center", color=col, fontsize=9)
    print(t, y.max(), np.trapezoid(y, H) if hasattr(np, "trapezoid") else np.trapz(y, H))
a.set(xlim=(6, 18), ylim=(0, 1.08), xticks=[6, 12, 18], yticks=[0, .5, 1], xlabel="solar time (h)", ylabel="share of full beam", title="(a) slopes")
t = np.r_[0, .05, .2, .5, np.linspace(1, 10, 13)]
for lab, mu, Q, ls, col, dy in (("dry soil, open", 624.5, 60, "-", BLUE, 4.5), ("asphalt, open", 1193.7, 60, "--", INK, 3.2), ("asphalt, street", 1193.7, 60 * .447, "-.", RED, 1.5)):
    y = -2 * Q * np.sqrt(t * 3600 / np.pi) / mu
    b.plot(t, y, color=col, ls=ls); b.text(9.9, y[-1] + dy, lab, ha="right", color=col, fontsize=9)
b.set(xlim=(0, 10), ylim=(-22, 0), xticks=[0, 5, 10], yticks=[0, -10, -20], xlabel="hours after sunset", ylabel="change (K)", title="(b) surfaces at night")
u = np.r_[.2, np.linspace(1e4 / 28800, 2, 12), np.linspace(2.4, 8, 12)]
for h, ls, col in ((100, "--", INK), (200, "-", RED)):
    y = 40 * np.minimum(1e4 / u, 8 * 3600) / (1.2 * 1005 * h)
    c.plot(u, y, color=col, ls=ls, label=f"{h} m deep")
c.legend(fontsize=9, frameon=False)
c.set(xlim=(0, 8), ylim=(0, 10), xticks=[0, 2, 4, 6, 8], yticks=[0, 5, 10], xlabel="wind speed (m/s)", ylabel="warming (K)", title="(c) wind")
fig.tight_layout()
save(fig)
# strip indentation, comments and spare decimals of the paths to keep the file light
import re
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\n\s+", "\n", re.sub(r"<!--.*?-->", "", svg.read_text()))
svg.write_text(re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\.\d\d)\d+", r"\1", m[0]), text))
