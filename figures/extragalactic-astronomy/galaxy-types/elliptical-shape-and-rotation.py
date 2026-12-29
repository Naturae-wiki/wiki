"""Two computed panels for the page extragalactic-astronomy/galaxy-types/elliptical-galaxies.

Left: apparent ellipticity of oblate spheroids of intrinsic ellipticity 0.6, 0.4 and 0.2 against inclination.
Right: V/sigma that an isotropic oblate galaxy seen edge-on needs to be flattened by rotation alone, from the
tensor virial theorem with W_xx/W_zz of a body stratified on similar spheroids, and the page's worked example.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9))
i = np.linspace(0, 90, 31)
r = np.radians(i)
for e0, col, ls in ((0.6, RED, "-"), (0.4, BLUE, "--"), (0.2, GREEN, ":")):
    a.plot(i, 1 - np.sqrt(np.cos(r)**2 + (1 - e0)**2 * np.sin(r)**2), color=col, ls=ls, lw=2)
    a.text(91.5, e0, f"E{e0 * 10:.0f}", color=col, va="center", fontsize=12)
a.set(xlim=(0, 90), ylim=(0, 0.7), xticks=[0, 30, 60, 90], yticks=[0, 0.2, 0.4, 0.6],
      xlabel="inclination (degrees)", ylabel="apparent ellipticity")
a.text(2, 0.11, "face-on", fontsize=12)
a.text(88, 0.65, "edge-on", fontsize=12, ha="right")

eps = np.linspace(0.005, 0.7, 40)
q = 1 - eps
e = np.sqrt(1 - q**2)
A1 = q / e**3 * (np.arcsin(e) - e * q)
A3 = 2 / e**2 - 2 * q / e**3 * np.arcsin(e)
v = np.sqrt(A1 / (A3 * q**2) - 1)
b.plot(eps, v, color=INK, lw=2)
b.fill_between(eps, v, 0, color=BLUE, alpha=0.12, lw=0)
b.plot([0.2], [0.12], "o", color=RED, ms=7)
b.text(0.225, 0.105, "worked example", color=RED, fontsize=12, va="center")
b.text(0.04, 0.95, "isotropic, flattened\nby rotation alone", fontsize=12, va="center")
b.annotate("", xy=(0.43, 0.775), xytext=(0.33, 0.87), arrowprops=dict(arrowstyle="-", color=INK, lw=1))
b.text(0.67, 0.42, "too slow: flattened\nby anisotropy", color=BLUE, fontsize=12, ha="right", va="center")
b.set(xlim=(0, 0.7), ylim=(0, 1.2), xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.4, 0.8, 1.2],
      xlabel="ellipticity, seen edge-on", ylabel="V/σ")
fig.tight_layout(w_pad=3)
save(fig)
