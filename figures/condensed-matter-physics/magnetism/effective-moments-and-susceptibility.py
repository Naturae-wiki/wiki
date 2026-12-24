"""Left: effective moments of the trivalent rare-earth ions from Hund's rules, the spin-only values
and the observed ranges (Wikipedia, Magnetochemistry). Right: Curie susceptibility of 5e27 Dy3+ ions
per cubic metre and Pauli susceptibility of free electrons at the density of aluminium.
Used by content/condensed-matter-physics/magnetism/paramagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/effective-moments-and-susceptibility.py
"""
import re
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that returns to the baseline afterwards (a zero-width space carries the shift)."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Estimated width in pixels of a label, markup removed."""
    plain = re.sub(r"<[^>]*>|\u200b", "", s).replace("&gt;", ">").replace("&lt;", "<")
    return 6.9 * len(plain)


def text(x, y, s, anchor="start", color=INK, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    if "<tspan" in str(s) and anchor != "start":   # some renderers misplace anchored text with tspans
        x, anchor = x - width(s) / (2 if anchor == "middle" else 1), "start"
    left = x - {"start": 0, "middle": box / 2, "end": box}[anchor]
    back = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>' if box else ""
    return back + f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y + width(s) / 2:.1f}) rotate(-90)">{s}</text>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


# Observed effective moments in Bohr magnetons against the number of 4f electrons.
OBS = {1: (2.3, 2.5), 2: (3.4, 3.6), 3: (3.5, 3.6), 5: (1.4, 1.7), 6: (3.3, 3.5), 7: (7.9, 8.0), 8: (9.5, 9.8),
       9: (10.4, 10.6), 10: (10.4, 10.7), 11: (9.4, 9.6), 12: (7.1, 7.5), 13: (4.3, 4.9), 14: (0, 0)}
IONS = "La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu".split()
MU0, MUB, KB = 4e-7 * pi, 9.27401e-24, 1.380649e-23
HBAR, ME = 1.054572e-34, 9.109384e-31


def hund(n):
    """Effective moment, spin-only moment (both in Bohr magnetons) of a 4f^n ion."""
    s = min(n, 14 - n) / 2
    l = abs(sum((3 - i % 7) for i in range(n)))
    j = abs(l - s) if n <= 7 else l + s
    g = 1 + (j * (j + 1) + s * (s + 1) - l * (l + 1)) / (2 * j * (j + 1)) if j else 0
    return g * sqrt(j * (j + 1)), 2 * sqrt(s * (s + 1))


Y0, Y1 = 262, 30


def px(n):
    return 52 + n * 21


def py(p):
    return Y0 - p / 12 * (Y0 - Y1)


out = [f'<path d="M40 {Y1}V{Y0}H356" fill="none" stroke="{INK}"/>']
for p in range(0, 13, 2):
    out.append(f'<path d="M40 {py(p):.1f}h-4" stroke="{INK}"/>' + text(33, py(p) + 4, str(p), "end"))
for n, ion in enumerate(IONS):
    out.append(f'<g font-size="10">{text(px(n), Y0 + 15, ion, "middle")}{text(px(n), Y0 + 28, str(n), "middle")}</g>')
out.append(text(198, Y0 + 46, f"trivalent ion and number of 4{it('f')} electrons", "middle"))
out.append(vtext(12, 146, f"effective moment / {it('μ')}{sub('B')}"))
out.append(line([(px(n), py(hund(n)[1])) for n in range(15)], BLUE, 1.5, "6 4"))
out.append(line([(px(n), py(hund(n)[0])) for n in range(15)], RED, 1.5))
for n in range(15):
    out.append(f'<circle cx="{px(n)}" cy="{py(hund(n)[0]):.1f}" r="3.2" fill="{RED}"/>')
for n, (a, b) in OBS.items():
    m = (a + b) / 2
    a, b = min(a, m - 0.12), max(b, m + 0.12)
    out.append(f'<rect x="{px(n) - 6}" y="{py(b):.1f}" width="12" height="{py(a) - py(b):.1f}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
out.append(line([(48, 40), (72, 40)], RED, 1.5) + f'<circle cx="60" cy="40" r="3.2" fill="{RED}"/>' + text(78, 44, "Hund’s rules"))
out.append(line([(48, 57), (72, 57)], BLUE, 1.5, "6 4") + text(78, 61, "spin only"))
out.append(f'<rect x="54" y="70" width="12" height="8" fill="none" stroke="{INK}" stroke-width="1.3"/>' + text(78, 78, "observed"))


def qx(t):
    return 430 + (log10(t) - 1) / 2 * 215


def qy(c):
    return Y0 - (log10(c) + 6) / 6 * (Y0 - Y1)


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append(f'<path d="M430 {Y1}V{Y0}H650" fill="none" stroke="{INK}"/>')
for e in range(-6, 1):
    out.append(f'<path d="M430 {qy(10.0 ** e):.1f}h-4" stroke="{INK}"/>' + text(423, qy(10.0 ** e) + 4, "10" + str(e).translate(SUP) if e else "1", "end"))
for t in (10, 100, 1000):
    out.append(f'<path d="M{qx(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(qx(t), Y0 + 17, t, "middle"))
out.append(text(540, Y0 + 40, f"temperature {it('T')} (K)", "middle"))
out.append(vtext(382, 146, f"susceptibility {it('χ')}"))
curie = MU0 * 5e27 * (hund(9)[0] * MUB) ** 2 / (3 * KB)
n_al = 1.808e29
ef = HBAR**2 / (2 * ME) * (3 * pi**2 * n_al) ** (2 / 3)
pauli = 1.5 * MU0 * n_al * MUB**2 / ef
out.append(line([(qx(t), qy(curie / t)) for t in (10, 1000)], RED))
out.append(line([(qx(t), qy(pauli)) for t in (10, 1000)], BLUE, 2, "7 4"))
out.append(text(530, 62, "Dy³⁺ ions: Curie,") + text(530, 78, f"{it('χ')} = {it('C')}/{it('T')}"))
out.append(text(450, qy(pauli) - 24, "conduction electrons") + text(450, qy(pauli) - 9, "(Al density): Pauli"))
save(out, 660, 315)
