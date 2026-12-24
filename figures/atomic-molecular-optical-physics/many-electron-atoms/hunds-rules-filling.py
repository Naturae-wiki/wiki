"""Hund's rules: how the ground term is read from the boxes, and what the rules do not order.

Left: open shells of nitrogen, oxygen, titanium and iron. Each box is an orbital with the given
m_l; arrows are electrons. S, L and J follow from the sums. Right: measured terms of the
configuration 3d2 4s2 of titanium (NIST, cm^-1, J-weighted centres). The rules pick 3F as the
lowest term; ordering all terms by S first would wrongly put 3P below 1D.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/hunds-rules.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/hunds-rules-filling.py
"""
from fractions import Fraction
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
W, H, B = 680, 330, 26


def ground(l, n):
    """S, L, J of the ground level of n electrons in the subshell l."""
    size = 2 * l + 1
    up = [l - k for k in range(min(n, size))]
    down = [l - k for k in range(max(0, n - size))]
    s = Fraction(len(up) - len(down), 2)
    big_l = sum(up) + sum(down)
    return up, down, s, big_l, (abs(big_l - s) if n <= size else big_l + s)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for i, (name, conf, l, n) in enumerate((("N", "2p", 1, 3), ("O", "2p", 1, 4),
                                        ("Ti", "3d", 2, 2), ("Fe", "3d", 2, 6))):
    up, down, s, big_l, j = ground(l, n)
    y = 34 + i * 74
    out.append(f'<text x="10" y="{y + 18}">{name}  {conf}{str(n).translate(SUP)}</text>')
    path, arrows_up, arrows_down = "", "", ""
    for k in range(2 * l + 1):
        x, m = 76 + k * B, l - k
        path += f"M{x} {y}h{B}v{B}h-{B}z"
        if m in up:
            arrows_up += f"M{x + 9} {y + 21}V{y + 5}m-3 5l3 -5l3 5"
        if m in down:
            arrows_down += f"M{x + 18} {y + 5}V{y + 21}m-3 -5l3 5l3 -5"
        out.append(f'<text x="{x + B / 2}" y="{y + B + 14}" text-anchor="middle" '
                   f'font-size="11">{str(m).replace("-", "−")}</text>')
    out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>'
               f'<path d="{arrows_up}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
    if arrows_down:
        out.append(f'<path d="{arrows_down}" fill="none" stroke="{RED}" stroke-width="1.8"/>')
    term = f"{str(int(2 * s + 1)).translate(SUP)}{'SPDF'[big_l]}"
    out.append(f'<text x="222" y="{y + 11}">{it("S")} = {s}, {it("L")} = {big_l}, {it("J")} = {j}'
               f'</text><text x="222" y="{y + 29}" font-weight="bold">{term}'
               f'<tspan dy="4" font-size="9">{j}</tspan></text>')
    print(name, term, j)
out.append(f'<text x="76" y="18">{it("m")}<tspan dy="3" font-size="9">ℓ</tspan>'
           f'<tspan dy="-3"> below each box</tspan></text>')

F = (5 * 0 + 7 * 170.134 + 9 * 386.875) / 21
P = (1 * 8436.617 + 3 * 8492.421 + 5 * 8602.342) / 9
D, G = 7255.354, 12118.394
print(f"3F {F:.1f}  1D {D:.0f}  3P {P:.1f}  1G {G:.0f}  3P-3F {P - F:.0f}")
TOP, BOT = 40, 290


def ey(e):
    return BOT - e / 13000 * (BOT - TOP)


axis = f"M432 {TOP}V{BOT}" + "".join(f"M432 {ey(e):.1f}h-4" for e in range(0, 12001, 4000))
out.append(f'<path d="{axis}" fill="none" stroke="{INK}"/>')
for e in range(0, 12001, 4000):
    out.append(f'<text x="424" y="{ey(e) + 4:.1f}" text-anchor="end">{e}</text>')
out.append(f'<text x="384" y="18">Ti 3d²4s², energy (cm⁻¹)</text>')
for e, lab, c, dash in ((F, "³F", BLUE, ""), (P, "³P", BLUE, ""),
                        (D, "¹D", RED, ' stroke-dasharray="7 4"'),
                        (G, "¹G", RED, ' stroke-dasharray="7 4"')):
    out.append(f'<path d="M446 {ey(e):.1f}h84" stroke="{c}" stroke-width="2.4"{dash}/>'
               f'<text x="538" y="{ey(e) + 4:.1f}">{lab}  {e:.0f}</text>')
out.append(f'<path d="M446 312h30" stroke="{BLUE}" stroke-width="2.4"/>'
           f'<text x="482" y="316">triplet</text>'
           f'<path d="M546 312h30" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 4"/>'
           f'<text x="582" y="316">singlet</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
