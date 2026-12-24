"""First ionization energy of the elements against atomic number, Z = 1 to 88.

The energy drops at the start of each period, when an electron has to open a new shell, and
rises towards the noble gases. Values from the NIST Atomic Spectra Database, in eV.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/periodic-table.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/ionization-energies.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
IE = [
    13.598, 24.587, 5.392, 9.323, 8.298, 11.26, 14.534, 13.618, 17.423, 21.565, 5.139, 7.646,
    5.986, 8.152, 10.487, 10.36, 12.968, 15.76, 4.341, 6.113, 6.561, 6.828, 6.746, 6.767, 7.434,
    7.902, 7.881, 7.64, 7.726, 9.394, 5.999, 7.899, 9.789, 9.752, 11.814, 14., 4.177, 5.695,
    6.217, 6.634, 6.759, 7.092, 7.119, 7.361, 7.459, 8.337, 7.576, 8.994, 5.786, 7.344, 8.608,
    9.01, 10.451, 12.13, 3.894, 5.212, 5.577, 5.539, 5.47, 5.525, 5.582, 5.644, 5.67, 6.15,
    5.864, 5.939, 6.021, 6.108, 6.184, 6.254, 5.426, 6.825, 7.55, 7.864, 7.834, 8.438, 8.967,
    8.959, 9.226, 10.438, 6.108, 7.417, 7.286, 8.418, 9.318, 10.748, 4.073, 5.278
]
NOBLE = {2: "He", 10: "Ne", 18: "Ar", 36: "Kr", 54: "Xe", 86: "Rn"}
ALKALI = {3: "Li", 11: "Na", 19: "K", 37: "Rb", 55: "Cs", 87: "Fr"}
STARTS = [1, 3, 11, 19, 37, 55, 87]
W, H, LEFT, RIGHT, TOP, BOT = 700, 340, 46, 672, 46, 296
assert len(IE) == 88


def x(z):
    return LEFT + z / 89 * (RIGHT - LEFT)


def y(e):
    return BOT - e / 26 * (BOT - TOP)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
seps = "".join(f"M{x(z - 0.5):.1f} {TOP - 8}V{BOT}" for z in STARTS[1:])
out.append(f'<path d="{seps}" stroke="{INK}" stroke-width="0.7" stroke-dasharray="2 4"/>')
ticks = "".join(f"M{LEFT} {y(e):.1f}h-4" for e in range(0, 26, 5))
ticks += "".join(f"M{x(z):.1f} {BOT}v4" for z in range(0, 81, 10))
out.append(f'<path d="M{LEFT} {TOP - 8}V{BOT}H{RIGHT}{ticks}" fill="none" stroke="{INK}"/>')
for e in range(0, 26, 5):
    out.append(f'<text x="{LEFT - 8}" y="{y(e) + 4:.1f}" text-anchor="end">{e}</text>')
for z in range(0, 81, 10):
    out.append(f'<text x="{x(z):.1f}" y="{BOT + 18}" text-anchor="middle">{z}</text>')
out.append(f'<text x="{(LEFT + RIGHT) / 2}" y="{H - 8}" text-anchor="middle">atomic number Z</text>'
           f'<text x="6" y="14">first ionization energy (eV)</text>')
for p, (a, b) in enumerate(zip(STARTS, STARTS[1:]), 1):
    mid = (x(a - 0.5) + x(b - 0.5)) / 2
    out.append(f'<text x="{mid:.1f}" y="{TOP - 14}" text-anchor="middle" font-size="11">'
               f'{"period " if p > 3 else ""}{p}</text>')
line = "M" + "L".join(f"{x(z):.1f} {y(e):.1f}" for z, e in enumerate(IE, 1))
out.append(f'<path d="{line}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
dots = "".join(f"M{x(z):.1f} {y(e):.1f}h0" for z, e in enumerate(IE, 1)
               if z not in NOBLE and z not in ALKALI)
out.append(f'<path d="{dots}" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>')
for z, s in NOBLE.items():
    out.append(f'<circle cx="{x(z):.1f}" cy="{y(IE[z - 1]):.1f}" r="4" fill="{BLUE}"/>'
               f'<text x="{x(z) + 7:.1f}" y="{y(IE[z - 1]) - 3:.1f}" fill="{BLUE}">{s}</text>')
for z, s in ALKALI.items():
    cx, cy = x(z), y(IE[z - 1])
    out.append(f'<path d="M{cx - 4:.1f} {cy - 4:.1f}h8v8h-8z" fill="{RED}"/>'
               f'<text x="{cx + 5:.1f}" y="{cy + 16:.1f}" fill="{RED}">{s}</text>')
for z, s, dx, dy in ((7, "N", -13, -2), (8, "O", -4, 17), (30, "Zn", -4, -8), (80, "Hg", -8, -8)):
    out.append(f'<text x="{x(z) + dx:.1f}" y="{y(IE[z - 1]) + dy:.1f}">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
