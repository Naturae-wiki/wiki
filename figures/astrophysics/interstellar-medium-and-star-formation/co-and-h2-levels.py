"""Why cold molecular hydrogen is dark and carbon monoxide is bright.

Left: lowest rotational levels of H2 that a cold cloud could connect by radiation (J = 0 and 2) on a scale
of energy divided by Boltzmann's constant. Middle: the CO levels on a scale 12 times finer. Right:
share of CO molecules in each level at 10 K, from the Boltzmann factor (2J+1) exp(-E/kT).
Used by content/astrophysics/interstellar-medium-and-star-formation/molecular-clouds.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/co-and-h2-levels.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, BOT, TOP = 660, 330, 280, 50
T = 10.0
E_H2 = 510.0                                       # K, from the 28.2 micrometre line
E_CO = [5.53 * j * (j + 1) / 2 for j in range(9)]  # K, rigid rotor; J=1-0 at 115.27 GHz

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def axis(x, top, step):
    def py(e):
        return BOT - e / top * (BOT - TOP)
    out.append(f'<path d="M{x} {TOP - 8}V{BOT}" stroke="{INK}"/>')
    for e in range(0, int(top) + 1, step):
        out.append(f'<path d="M{x} {py(e):.1f}h-5" stroke="{INK}"/>')
        text(x - 8, py(e) + 5, e, "end")
    return py


def down(x, y1, y2, color):
    """Arrow for an emitted photon, from level y1 down to level y2."""
    out.append(f'<path d="M{x} {y1:.1f}V{y2 - 2:.1f}M{x - 4} {y2 - 9:.1f}L{x} {y2 - 2:.1f}l4 -7" '
               f'fill="none" stroke="{color}" stroke-width="1.8"/>')


text(140, 24, "hydrogen, H₂", extra=' font-weight="bold"')
text(395, 24, "carbon monoxide, CO", extra=' font-weight="bold"')
text(588, 24, "CO at 10 K", extra=' font-weight="bold"')
text(0, 0, "energy / k (K)", extra=f' transform="translate(16 {(TOP + BOT) / 2:.0f}) rotate(-90)"')
py = axis(62, 600, 100)
for j, e in ((0, 0), (2, E_H2)):
    out.append(f'<path d="M80 {py(e):.1f}h90" stroke="{INK}" stroke-width="2.4"/>')
    text(176, py(e) + 5, f"J = {j}", "start")
down(125, py(E_H2), py(0), RED)
text(133, 160, "28 μm", "start", RED)
out.append(f'<path d="M62 {py(T):.1f}h112" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
text(134, py(T) - 7, "gas at 10 K", "start", BLUE)

py = axis(302, 50, 10)
for j in range(4):
    out.append(f'<path d="M320 {py(E_CO[j]):.1f}h110" stroke="{INK}" stroke-width="2.4"/>')
    text(436, py(E_CO[j]) + 5, f"J = {j}", "start")
for x, j, lab in ((340, 1, "2.6 mm"), (340, 2, "1.3 mm"), (340, 3, "0.87 mm")):
    down(x, py(E_CO[j]), py(E_CO[j - 1]), RED)
    text(x + 8, (py(E_CO[j]) + py(E_CO[j - 1])) / 2 + (-6 if j == 2 else 5), lab, "start", RED)
out.append(f'<path d="M302 {py(T):.1f}h195" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
text(499, py(T) - 6, "10 K", "end", BLUE)

w = [(2 * j + 1) * exp(-e / T) for j, e in enumerate(E_CO)]
print("shares of CO levels:", [round(v / sum(w), 3) for v in w], " H2 J=2/J=0:", 5 * exp(-E_H2 / T))
for j in range(4):
    share = w[j] / sum(w)
    out.append(f'<rect x="530" y="{py(E_CO[j]) - 6:.1f}" width="{share * 170:.1f}" height="12" fill="{GREEN}"/>')
    text(536 + share * 170, py(E_CO[j]) + 5, f"{share * 100:.0f}%", "start")
text(588, BOT + 28, "share in each level")
text(140, BOT + 28, "one step: 510 K")
text(395, BOT + 28, "first step: 5.5 K")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
