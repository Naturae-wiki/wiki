"""Two-slit setup for the Aharonov-Bohm effect and the shift of the fringes.

Left: two paths from the source to the screen, on either side of a solenoid whose field is confined
inside it; dashed circles are lines of the vector potential (counterclockwise for B out of the page). Right: intensity on the screen for an
electron, I = envelope * cos^2(delta/2) with delta = 2 pi (y/D - Phi/(h/e)), for Phi = 0 and for
Phi = h/4e. The slit width is one sixth of the slit distance, which fixes the envelope.
Used by content/quantum-mechanics/three-dimensional-problems/aharonov-bohm-effect.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/three-dimensional-problems/aharonov-bohm-fringes.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
CY, DY = 165, 33            # pixel row of y = 0 and pixels per fringe spacing
X0, XW = 452, 180           # right plot: column of zero intensity, pixels for intensity 1


def envelope(y):
    """Single-slit factor, y in fringe spacings."""
    u = pi * y / 6
    return 1.0 if u == 0 else (sin(u) / u) ** 2


def intensity(y, f):
    """Electron intensity for flux f in units of h/e, field out of the page."""
    return envelope(y) * cos(pi * (y - f)) ** 2


def curve(fn):
    pts = (i / 16 - 4 for i in range(129))
    return " ".join(f"{X0 + XW * fn(y):.1f},{CY - DY * y:.1f}" for y in pts)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
# --- setup ---
out.append(f'<g fill="none"><path d="M130 33V118M130 132V198M130 212V297" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M370 33V297" stroke="{INK}" stroke-width="2"/>'
           f'<g stroke="{GREEN}" stroke-dasharray="4 3"><circle cx="172" cy="{CY}" r="21"/>'
           f'<circle cx="172" cy="{CY}" r="31"/></g>'
           f'<path d="M175 131l-6 3l6 3M169 193l6 3l-6 3" stroke="{GREEN}"/>'
           f'<path d="M34 {CY}L130 125L370 99" stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 4"/>'
           f'<path d="M34 {CY}L130 205L370 99" stroke="{RED}" stroke-width="2"/>'
           f'<path d="M262 106l10 4l-9 6" stroke="{BLUE}" stroke-width="2"/>'
           f'<path d="M260 142l12 0l-7 9" stroke="{RED}" stroke-width="2"/></g>')
out.append(f'<circle cx="34" cy="{CY}" r="5"/><circle cx="172" cy="{CY}" r="11" fill="#fff" stroke="{INK}" '
           f'stroke-width="2"/><circle cx="172" cy="{CY}" r="3"/><circle cx="370" cy="99" r="4"/>')
out.append(f'<text x="14" y="{CY + 24}">source</text><text x="96" y="318">two slits</text>'
           f'<text x="345" y="318">screen</text>'
           f'<text x="188" y="108" fill="{BLUE}">upper path</text>'
           f'<text x="245" y="180" fill="{RED}">lower path</text>'
           f'<text x="160" y="236">solenoid: {it("B")} out of the page,</text>'
           f'<text x="160" y="252">flux {it("Φ")}, only inside the circle</text>'
           f'<text x="160" y="274" fill="{GREEN}">lines of {it("A")} (dashed)</text>')
# --- pattern ---
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} 33V297"/><path d="'
           + "".join(f"M{X0} {CY - DY * k}h-4" for k in range(-4, 5)) + '"/>')
out.append(f'<polyline points="{curve(envelope)}" stroke-dasharray="1.5 3"/>'
           f'<polyline points="{curve(lambda y: intensity(y, 0))}" stroke="{BLUE}" stroke-width="1.6" '
           f'stroke-dasharray="6 3"/>'
           f'<polyline points="{curve(lambda y: intensity(y, 0.25))}" stroke="{RED}" stroke-width="2"/>'
           f'<path d="M470 14h24" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="6 3"/>'
           f'<path d="M560 14h24" stroke="{RED}" stroke-width="2"/></g>')
out.append(f'<text x="499" y="18">{it("Φ")} = 0</text><text x="589" y="18">{it("Φ")} = {it("h")}/4{it("e")}</text>')
out.append('<g text-anchor="end">' + "".join(
    f'<text x="{X0 - 8}" y="{CY - DY * k + 4}">{str(k).replace("-", "−")}</text>' for k in range(-4, 5)) + '</g>')
out.append(f'<text transform="translate(416 {CY}) rotate(-90)" text-anchor="middle">'
           f'position on the screen / fringe spacing</text>'
           f'<text x="542" y="318" text-anchor="middle">intensity (dotted: envelope)</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
