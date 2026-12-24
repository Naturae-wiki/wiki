"""Two numbers that shape an ultrasound image.

(a) Fraction of the incident intensity reflected at normal incidence, R = ((Z2 - Z1)/(Z2 + Z1))^2,
    for soft tissue (Z1 = 1.63 MRayl) against muscle (1.70), fat (1.38), bone (7.8) and air
    (413 Rayl), on a log axis. Typical textbook impedances; real tissues vary.
(b) Doppler shift f_D = 2 f0 v cos(theta) / c for blood at v = 0.5 m/s, f0 = 4 MHz,
    c = 1540 m/s, against the angle theta between beam and flow; at 60 degrees it is 1.3 kHz.
Used by content/medical-physics/medical-physics/ultrasound-imaging.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/ultrasound-reflection-and-doppler.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
Z_TISSUE = 1.63e6
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, y0, y1, xlabel, ylabel, title):
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 50
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)


def ytick(x, y, label):
    out.append(f'<line x1="{x - 5}" y1="{y:.1f}" x2="{x}" y2="{y:.1f}" stroke="{INK}"/>')
    text(x - 9, y + 4, label, anchor="end")


# (a) reflected fraction, log scale from 1e-4 to 1
x0, x1, y0, y1 = 90, 330, 40, 260
sy = lambda r: y1 - (y1 - y0) * (math.log10(r) + 4) / 4
axes(x0, x1, y0, y1, "interface with soft tissue", "reflected intensity", "(a) how much is reflected")
for e, lab in ((-4, "0.01%"), (-3, "0.1%"), (-2, "1%"), (-1, "10%"), (0, "100%")):
    ytick(x0, sy(10 ** e), lab)
others = (("muscle", 1.70e6), ("fat", 1.38e6), ("bone", 7.8e6), ("air", 413.0))
bw = 36
for k, (name, z) in enumerate(others):
    r = ((z - Z_TISSUE) / (z + Z_TISSUE)) ** 2
    xc = x0 + 30 + 58 * k
    out.append(f'<rect x="{xc - bw / 2:.1f}" y="{sy(r):.1f}" width="{bw}" height="{y1 - sy(r):.1f}" '
               f'fill="{BLUE}" fill-opacity="0.75" stroke="{INK}" stroke-width="1"/>')
    text(xc, y1 + 18, name)
    if r < 0.995:
        text(xc, sy(r) - 6, f"{100 * r:.2g}%", INK, 11)
    else:  # the air bar reaches the top: label it inside
        text(xc, sy(r) + 16, "99.9%", "#ffffff", 11)

# (b) Doppler shift against angle
x0, x1, y0, y1 = 460, 690, 40, 260
sx = lambda a: x0 + (x1 - x0) * a / 90
sy = lambda f: y1 - (y1 - y0) * f / 3000
axes(x0, x1, y0, y1, "angle between beam and flow", "Doppler shift (Hz)", "(b) blood at 0.5 m/s, 4 MHz")
for a in (0, 30, 60, 90):
    out.append(f'<line x1="{sx(a):.1f}" y1="{y1}" x2="{sx(a):.1f}" y2="{y1 + 5}" stroke="{INK}"/>')
    text(sx(a), y1 + 19, f"{a}\u00b0")
for f in (0, 1000, 2000, 3000):
    ytick(x0, sy(f), f"{f}")
fd = lambda a: 2 * 4e6 * 0.5 * math.cos(math.radians(a)) / 1540
pts = " ".join(f"{'M' if i == 0 else 'L'} {sx(90 * i / 45):.1f} {sy(fd(90 * i / 45)):.1f}" for i in range(46))
out.append(f'<path d="{pts}" fill="none" stroke="{RED}" stroke-width="2"/>')
out.append(f'<circle cx="{sx(60):.1f}" cy="{sy(fd(60)):.1f}" r="4" fill="{RED}"/>')
text(sx(60) + 8, sy(fd(60)) - 8, f"60\u00b0: {fd(60):.0f} Hz", RED, 12, "start")
text(sx(2), sy(fd(0)) - 8, f"0\u00b0 (along the flow): {fd(0):.0f} Hz", RED, 12, "start")
out.append(f'<line x1="{sx(90):.1f}" y1="{y0}" x2="{sx(90):.1f}" y2="{y1}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="3 3"/>')
text(sx(90) - 4, sy(2000), "no shift", INK, 11, "end")
text(sx(90) - 4, sy(2000) + 14, "at 90\u00b0", INK, 11, "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
