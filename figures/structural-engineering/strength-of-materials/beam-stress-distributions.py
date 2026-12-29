"""Bending and shear stress over the depth of the I-section of the example, to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

h, b, tf, tw = 300, 150, 11, 7            # mm
hw = h - 2 * tf
I = (b * h**3 - (b - tw) * hw**3) / 12
M, V = 81e6, 54e3                         # N mm, N
fig, (s, p, q) = plt.subplots(1, 3, figsize=(8.4, 3.9), gridspec_kw=dict(width_ratios=[1.15, 1, 1]))
for x, y, w, hh, c in ((-75, 139, 150, 11, "#e5cdc7"), (-75, -150, 150, 11, "#e5cdc7"), (-3.5, -139, 7, 278, "#c9d8e3")):
    s.add_patch(plt.Rectangle((x, y), w, hh, fc=c, ec=INK, lw=1))
s.plot([-90, 90], [0, 0], color=INK, ls="-.", lw=1)
s.text(12, 8, "neutral axis", fontsize=9)
s.text(0, 160, "150 × 11", ha="center", fontsize=9); s.text(12, -80, "web 7", fontsize=9)
s.annotate("", (-60, -150), (-60, 150), arrowprops=dict(arrowstyle="<->", color=INK, lw=.9, shrinkA=0, shrinkB=0))
s.text(-64, 45, "300", rotation=90, ha="right", va="center", fontsize=9)
s.set_xlim(-95, 95); s.set_ylim(-178, 185); bare(s)
sm = M * 150 / I
p.fill([0, -sm, 0], [0, 150, 150], fc="#c9d8e3"); p.fill([0, sm, 0], [0, -150, -150], fc="#e5cdc7")
p.plot([-sm, sm], [150, -150], color=RED, lw=2); p.plot([0, 0], [-150, 150], color=INK, lw=1)
p.text(-sm, 160, "−149", ha="center", fontsize=9); p.text(sm, -172, "+149", ha="center", fontsize=9)
p.text(95, 60, "compression\nabove", ha="center", fontsize=9)
p.text(-75, -80, "tension\nbelow", ha="center", fontsize=9)
p.set_xlabel(r"$\sigma$ (MPa), midspan"); p.set_xlim(-190, 195)
y = np.linspace(-139, 139, 41)
Q = b * tf * (h - tf) / 2 + tw * ((hw / 2)**2 - y**2) / 2
t = V * Q / (I * tw)
yf = np.linspace(139, 150, 5); tfl = V * (150**2 - yf**2) / (2 * I)
X = np.r_[tfl[::-1], t, tfl]; Y = np.r_[-yf[::-1], y, yf]
q.fill(X, Y, fc="#c9d8e3"); q.plot(X, Y, color=BLUE, lw=2); q.plot([0, 0], [-150, 150], color=INK, lw=1)
q.text(30, 0, "29.0", va="center", fontsize=9); q.text(24.5, 139, "22.6", va="center", fontsize=9)
q.text(3, 160, "1.1 in the flange", fontsize=9)
q.set_xlim(0, 37); q.set_xlabel(r"$\tau$ (MPa), support")
for a in (p, q):
    a.set_ylim(-178, 185); a.set_yticks([]); a.spines[["left", "right", "top"]].set_visible(False)
fig.tight_layout(); save(fig)
