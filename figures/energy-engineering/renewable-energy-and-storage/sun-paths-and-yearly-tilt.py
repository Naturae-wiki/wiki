import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

LAT = np.radians(45)


def beam(sa):
    """Clear-sky beam irradiance (W/m2) from the sine of the Sun's altitude."""
    am = 1 / np.maximum(sa, 1e-3)
    return np.where(sa > 0, 1361 * 0.7 ** (am ** 0.678), 0)


fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2))

# Sun paths: altitude against azimuth from north through east
for dec, col, ls, name, y in ((23.44, RED, "-", "June", 71), (0, INK, "--", "equinox", 48),
                              (-23.44, BLUE, "-.", "December", 24.5)):
    d = np.radians(dec)
    h0 = np.arccos(-np.tan(LAT) * np.tan(d))
    h = np.linspace(-h0, h0, 37)
    alt = np.arcsin(np.sin(LAT) * np.sin(d) + np.cos(LAT) * np.cos(d) * np.cos(h))
    az = np.degrees(np.arctan2(np.sin(h), np.cos(h) * np.sin(LAT) - np.tan(d) * np.cos(LAT))) + 180
    a1.plot(az, np.degrees(alt), color=col, ls=ls)
    a1.text(180, y, name, color=col, ha="center", fontsize=10)
    H = np.radians(np.array([-90, -45, 0, 45, 90]))
    sh = np.sin(LAT) * np.sin(d) + np.cos(LAT) * np.cos(d) * np.cos(H)
    H, sh = H[sh > 0.01], sh[sh > 0.01]
    z = np.degrees(np.arctan2(np.sin(H), np.cos(H) * np.sin(LAT) - np.tan(d) * np.cos(LAT))) + 180
    a1.plot(z, np.degrees(np.arcsin(sh)), "o", color=col, ms=4)
a1.set(xlim=(45, 315), ylim=(0, 80), xticks=[90, 180, 270], yticks=[0, 30, 60], ylabel="altitude (°)",
       xlabel="azimuth", )
a1.set_xticklabels(["E", "S", "W"])

# Yearly irradiation against tilt
n = np.arange(1, 366)
dec = np.radians(23.44) * np.sin(2 * np.pi * (284 + n) / 365)
H, D = np.meshgrid(np.linspace(-np.pi, np.pi, 481)[:-1], dec)
sa = np.sin(LAT) * np.sin(D) + np.cos(LAT) * np.cos(D) * np.cos(H)
b = beam(sa)
gh = b * np.maximum(sa, 0) + 0.1 * b


def year(deg, cloud):
    t = np.radians(deg)
    inc = np.maximum(np.sin(LAT - t) * np.sin(D) + np.cos(LAT - t) * np.cos(D) * np.cos(H), 0)
    sky, gnd = (1 + np.cos(t)) / 2, 0.2 * (1 - np.cos(t)) / 2
    clear = b * inc + 0.1 * b * sky + gh * gnd
    grey = 0.25 * gh * (sky + gnd)
    return np.mean((1 - cloud) * clear + cloud * grey) * 8.76


tilt = np.arange(0, 91, 6)
for c, col, ls, name in ((0, RED, "-", "clear sky"), (0.5, INK, "--", "half cloud"),
                         (0.8, BLUE, "-.", "80% cloud")):
    y = np.array([year(t, c) for t in tilt])
    f = np.linspace(0, 90, 181)
    i = np.argmax(np.interp(f, tilt, y))
    fine = np.array([year(t, c) for t in range(20, 46)])
    k = 20 + int(fine.argmax())
    print(name, k, fine.max(), y[0] / fine.max(), y[-1] / fine.max())
    a2.plot(tilt, y, color=col, ls=ls)
    a2.plot(k, fine.max(), "o", color=col, ms=5)
    a2.text(k, fine.max() + 70, f"{name}: {k}°", color=col, ha="center", fontsize=10)
a2.set(xlim=(0, 90), ylim=(0, 2600), xticks=[0, 45, 90], yticks=[0, 1000, 2000], xlabel="tilt (°)",
       ylabel="yearly kWh/m²")
fig.tight_layout()
save(fig)
