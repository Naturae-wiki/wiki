"""Annual-mean energy budget by latitude for an idealised Earth, and the transport it implies.

Top: daily insolation at the top of the atmosphere averaged over a circular orbit (solar
constant 1361 W/m2, obliquity 23.5 degrees), times 1 - albedo with a uniform albedo of 0.30,
compared with a uniform outgoing infrared flux equal to its global mean (the limit of perfect
heat transport). Bottom: the northward energy transport needed to balance the difference,
integrated from the South Pole. Used by
content/meteorology/general-circulation/poleward-energy-transport.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

S0, eps, alb, a = 1361.0, np.radians(23.5), 0.30, 6.371e6
lat = np.linspace(-89.5, 89.5, 180)
phi = np.radians(lat)
lam = np.linspace(0, 2 * np.pi, 361)[:-1]
dec = np.arcsin(np.sin(eps) * np.sin(lam))
P, D = np.meshgrid(phi, dec, indexing="ij")
h0 = np.arccos(np.clip(-np.tan(P) * np.tan(D), -1, 1))
Q = (S0 / np.pi * (h0 * np.sin(P) * np.sin(D) + np.cos(P) * np.cos(D) * np.sin(h0))).mean(1)
w = np.cos(phi)
asr = (1 - alb) * Q
olr = np.sum(asr * w) / np.sum(w)
T = 2 * np.pi * a**2 * np.cumsum((asr - olr) * w) * np.radians(1.0) / 1e15

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.6), sharex=True)
s = slice(None, None, 6)
ax1.plot(lat[s], asr[s], color=RED, lw=2, label="absorbed sunlight")
ax1.plot([-90, 90], [olr, olr], color=BLUE, lw=2, ls="--", label="outgoing infrared")
ax1.set_ylabel("W/m²")
ax1.set_ylim(0, 350)
ax1.legend(frameon=False, fontsize=12, loc="lower center")
ax2.plot(lat[s], T[s], color=INK, lw=2)
ax2.axhline(0, color=INK, lw=0.8)
ax2.set_ylabel("northward transport (PW)")
ax2.set_xlabel("latitude (degrees)")
ax2.set_xticks([-90, -60, -30, 0, 30, 60, 90])
ax2.set_yticks([-6, -3, 0, 3, 6])
print(round(olr, 1), round(T.max(), 2), lat[np.argmax(T)])
save(fig)
