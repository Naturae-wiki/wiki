"""Annual parallax, and the distance ranges covered by the rungs of the distance ladder.

Left: a nearby star seen from two points of the Earth's orbit half a year apart; the parallax p is the
angle subtended at the star by the orbit's radius (angles hugely exaggerated). Right: approximate range
of each method on a logarithmic scale in parsecs. The parallax limit is computed as the distance at which
an uncertainty of 0.02 milliarcseconds is 10 per cent of the parallax; the lower Hubble-flow limit as the
distance at which random velocities of 300 km/s are 10 per cent of the recession at 70 km/s/Mpc.
Used by content/astrophysics/observational-foundations/astronomical-distances.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/observational-foundations/parallax-and-distance-ladder.py
"""
from math import log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 370
AU_IN_PC = pi / 648000


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: parallax triangle. Sun at (130, 300), Earth's orbit of radius 75 px seen obliquely, star above ---
SX, SY, A, STAR = 130, 292, 78, 130
k = 48 / (SY - STAR)          # lines of sight prolonged 48 px beyond the star
out.append(f'<ellipse cx="{SX}" cy="{SY}" rx="{A}" ry="24" fill="none" stroke="{INK}"/>')
for s in (-1, 1):
    out.append(f'<path d="M{SX + s * A} {SY}L{SX} {STAR}" stroke="{BLUE}" stroke-width="1.8"/>'
               f'<path d="M{SX} {STAR}L{SX - s * A * k:.1f} {STAR - 48}" stroke="{BLUE}" stroke-dasharray="5 4"/>'
               f'<circle cx="{SX + s * A}" cy="{SY}" r="5" fill="{BLUE}"/>')
out.append(f'<path d="M{SX} {SY}V{STAR}M{SX} {SY}H{SX + A}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<circle cx="{SX}" cy="{SY}" r="8" fill="{OCHRE}"/><circle cx="{SX}" cy="{STAR}" r="6" fill="{RED}"/>')
r = 62                        # arc marking the angle p at the star, from the axis to the right-hand line
norm = (A * A + (SY - STAR) ** 2) ** 0.5
out.append(f'<path d="M{SX} {STAR + r}A{r} {r} 0 0 0 {SX + r * A / norm:.1f} {STAR + r * (SY - STAR) / norm:.1f}" '
           f'fill="none" stroke="{RED}" stroke-width="2"/>')
for x, y in ((20, 60), (62, 42), (88, 68), (132, 38), (172, 62), (205, 46), (240, 66)):
    out.append(f'<circle cx="{x}" cy="{y}" r="2" fill="{INK}"/>')
out += [text(SX, 20, "distant background stars", INK, "middle"), text(SX + 14, STAR + 4, "nearby star", RED),
        text(SX + 10, STAR + 84, it("p"), RED), text(SX - 8, 222, it("d"), INK, "end"),
        text(SX + 38, SY - 5, "1 au", INK, "middle"), text(SX - 14, SY + 5, "Sun", INK, "end"),
        text(SX + A - 8, SY + 40, "Earth", BLUE, "middle"),
        text(SX - A + 8, SY + 40, "Earth", BLUE, "middle"), text(SX - A + 8, SY + 56, "6 months later", BLUE, "middle")]

# --- Right: rungs of the ladder ---
X0, X1, LO, HI = 308, 670, -6, 10


def px(d):
    return X0 + (log10(d) - LO) / (HI - LO) * (X1 - X0)


RUNGS = [("radar ranging, planets", 0.3 * AU_IN_PC, 10 * AU_IN_PC, OCHRE, ""),
         ("parallax", 1.3, 0.1 / 2e-5, BLUE, ""),
         ("Cepheid variables", 1e2, 2.9e7, RED, "10 3"),
         ("Type Ia supernovae", 3e6, 3e9, GREEN, "4 3"),
         ("Hubble flow", 300 / 70 / 0.1 * 1e6, 1e10, INK, "2 3")]
out.append(f'<path d="M{X0} 310H{X1}' + "".join(f"M{px(10.0 ** e):.1f} 310v5" for e in range(LO, HI + 1, 2))
           + f'" stroke="{INK}"/>')
for i, (name, a, b, col, dash) in enumerate(RUNGS):
    y = 278 - 52 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{px(a):.1f} {y}H{px(b):.1f}" stroke="{col}" stroke-width="10"{d}/>')
    x = px(a) if i < 1 else px(b)
    out.append(text(x, y - 11, name, col, "start" if i < 1 else "end"))
    print(name, f"{a:.3g} to {b:.3g} pc")
for e in range(LO, HI + 1, 2):
    lab = "1" if e == 0 else "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    out.append(text(px(10.0 ** e), 330, lab, INK, "middle"))
out += [text((X0 + X1) / 2, 354, "distance in parsecs", INK, "middle"),
        text((X0 + X1) / 2, 20, "where each method works", INK, "middle"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
