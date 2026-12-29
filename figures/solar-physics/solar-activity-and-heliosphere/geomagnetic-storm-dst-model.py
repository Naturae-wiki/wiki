"""Dst of three model storms, computed with the Burton equation and the O'Brien-McPherron
coefficients: a magnetic cloud with southward field, the same cloud with northward field, and a
stream interaction region followed by a fluctuating high-speed stream.
Used by content/solar-physics/solar-activity-and-heliosphere/geomagnetic-storms.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

dt = 0.05
t = np.arange(-6, 60 + dt / 2, dt)


def dst(e):
    """Integrate dD/dt = Q - D/tau for the driving field e (mV/m) in steps of dt hours."""
    d = np.zeros_like(e)
    for i in range(1, len(e)):
        q = -4.4 * (e[i] - 0.5) if e[i] > 0.5 else 0.0
        d[i] = d[i - 1] + dt * (q - d[i - 1] / (2.4 * np.exp(9.74 / (4.69 + e[i]))))
    return d


bump = (t >= 0) & (t < 8)
bz_cloud = np.where(bump, -20.0, 0.0)
v_cloud = 600.0
# interaction region: 5 h at -12 nT and 450 km/s, then Alfvenic swings of the field at 650 km/s
bz_sir = np.where((t >= 0) & (t < 5), -12.0, np.where(t >= 5, 3.5 * np.sin(2 * np.pi * (t - 5) / 6), 0.0))
v_sir = np.where(t < 5, 450.0, 650.0)
drive = lambda v, bz: v * np.maximum(-bz, 0) * 1e-3

fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 5.9), sharex=True, height_ratios=[1, 1.7])
s = slice(None, None, 20)
a.plot([-6, 0, 0, 8, 8, 60], [0, 0, -20, -20, 0, 0], color=RED, lw=2)
a.plot([-6, 0, 0, 8, 8, 60], [0, 0, 20, 20, 0, 0], color=GREEN, lw=2, ls=":")
a.plot(t[s], bz_sir[s], color=BLUE, lw=1.8, ls="--")
a.axhline(0, color=INK, lw=0.8)
a.set_ylabel("$B_z$ (nT)")
a.set_yticks([-20, 0, 20])
a.set_ylim(-26, 26)
a.text(41, 9, "stream", color=BLUE, fontsize=12)
a.text(9, 17, "cloud, north", color=GREEN, fontsize=12)
a.text(9, -20, "cloud, south", color=RED, fontsize=12)
b.plot(t[s], dst(drive(v_cloud, bz_cloud))[s], color=RED, lw=2.2)
b.plot(t[s], dst(drive(v_cloud, -bz_cloud))[s], color=GREEN, lw=2, ls=":")
b.plot(t[s], dst(drive(v_sir, bz_sir))[s], color=BLUE, lw=2, ls="--")
b.axhline(-50, color=INK, lw=0.8, ls=(0, (2, 4)))
b.text(59.5, -54, "storm", ha="right", va="top", fontsize=12)
b.text(20, -128, "south", color=RED, fontsize=12)
b.text(26, 5, "north", color=GREEN, fontsize=12)
b.text(13, -34, "stream", color=BLUE, fontsize=12)
b.set_ylim(-200, 25)
b.set_yticks([-200, -150, -100, -50, 0])
b.set_ylabel("Dst* (nT)")
b.set_xlabel("time (h)")
b.set_xticks([0, 12, 24, 36, 48, 60])
b.set_xlim(-6, 60)
fig.tight_layout()
save(fig)
if __name__ == "__main__":
    print([round(dst(e).min()) for e in (drive(v_cloud, bz_cloud), drive(v_sir, bz_sir))])
