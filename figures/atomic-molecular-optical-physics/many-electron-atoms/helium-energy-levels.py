"""Helium: the ground-state energy at three levels of approximation, and the lowest excited levels.

Left: total energy of the ground state 1s^2 (energy needed to remove both electrons, with a minus
sign) without electron repulsion, with repulsion to first order in perturbation theory, from the
variational method with an effective charge Z_eff = 27/16, and the measured value.
Right: the measured levels of the configurations 1s2s and 1s2p, in eV above the ground state,
split into a singlet column (parahelium) and a triplet column (orthohelium). Each triplet lies
below the singlet of the same configuration. Values from the NIST Atomic Spectra Database.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/helium-atom.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/helium-energy-levels.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
HARTREE = 27.211386  # eV
Z = 2
W, H, TOP, BOT = 660, 330, 30, 280

# Left panel: ground-state energy estimates (eV).
E_NONE = -Z**2 * HARTREE                       # two hydrogen-like 1s electrons, no repulsion
E_FIRST = E_NONE + 5 / 8 * Z * HARTREE          # plus <e^2/(4 pi eps0 r12)> = (5/8) Z hartree
ZEFF = Z - 5 / 16
E_VAR = -ZEFF**2 * HARTREE                      # minimum of the trial energy
E_EXP = -79.005                                 # measured (NIST)
GROUND = [("no repulsion", E_NONE, INK, ""), ("first order", E_FIRST, RED, "7 4"),
          ("variational", E_VAR, BLUE, "2 3"), ("measured", E_EXP, GREEN, "")]
LO, HI = -112.0, -70.0


def gy(e):
    return BOT - (e - LO) / (HI - LO) * (BOT - TOP)


# Right panel: measured excitation energies (eV above 1s^2), NIST ASD.
LEVELS = [("2¹S", 20.616, 0), ("2¹P", 21.218, 0), ("2³S", 19.820, 1), ("2³P", 20.964, 1)]
LIMIT = 24.587
RLO, RHI = 19.4, 25.0


def ry(e):
    return BOT - (e - RLO) / (RHI - RLO) * (BOT - TOP)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# ---- left axes ----
AX = 70
out.append(f'<path d="M{AX} {TOP}V{BOT}" fill="none" stroke="{INK}"/>')
for e in range(-110, -69, 10):
    y = round(gy(e))
    out.append(f'<path d="M{AX} {y}h-4" stroke="{INK}"/>'
               f'<text x="{AX - 7}" y="{y + 4}" text-anchor="end">{str(e).replace("-", "−")}</text>')
out.append(f'<text transform="translate(22 {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">'
           f'ground-state energy (eV)</text>')
for i, (name, e, col, dash) in enumerate(GROUND):
    x = AX + 14 + i * 72
    y = round(gy(e))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y}h46" stroke="{col}" stroke-width="3"{st}/>')
    val = f"{e:.1f}".replace("-", "−")
    out.append(f'<text x="{x + 23}" y="{y - 7}" text-anchor="middle" fill="{col}">{val}</text>')
    out.append(f'<text x="{x + 23}" y="{BOT + 18}" text-anchor="middle" font-size="10">{name}</text>')
out.append(f'<text x="{AX + 140}" y="{TOP - 12}" text-anchor="middle">ground state 1s²</text>')

# ---- right axes ----
RX = 420
out.append(f'<path d="M{RX} {TOP}V{BOT}" fill="none" stroke="{INK}"/>')
for e in range(20, 26):
    y = round(ry(e))
    out.append(f'<path d="M{RX} {y}h-4" stroke="{INK}"/>'
               f'<text x="{RX - 7}" y="{y + 4}" text-anchor="end">{e}</text>')
out.append(f'<text transform="translate({RX - 34} {(TOP + BOT) // 2}) rotate(-90)" '
           f'text-anchor="middle">energy above 1s² (eV)</text>')
ly = round(ry(LIMIT))
out.append(f'<path d="M{RX} {ly}H{W - 20}" stroke="{INK}" stroke-dasharray="5 3"/>')
out.append(f'<text x="{W - 20}" y="{ly + 16}" text-anchor="end">ionization, 24.59 (He⁺ + e⁻)</text>')
COLS = [(RX + 40, "singlets", RED, ""), (RX + 140, "triplets", BLUE, "7 3")]
for x, name, col, _ in COLS:
    out.append(f'<text x="{x + 30}" y="{BOT + 18}" text-anchor="middle">{name}</text>')
for name, e, c in LEVELS:
    x, _, col, dash = COLS[c]
    y = round(ry(e))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y}h60" stroke="{col}" stroke-width="3"{st}/>')
    out.append(f'<text x="{x + 66}" y="{y + 4}" fill="{col}">{name}</text>')
    out.append(f'<text x="{x - 4}" y="{y + 4}" text-anchor="end" font-size="10">{e:.2f}</text>')
# exchange splittings of 1s2s and 1s2p
out.append(f'<text x="{RX + 120}" y="{round(ry(23.2))}" text-anchor="middle" font-size="11">'
           f'singlet − triplet: 1s2s {20.616 - 19.820:.2f} eV,</text>'
           f'<text x="{RX + 120}" y="{round(ry(23.2)) + 15}" text-anchor="middle" font-size="11">'
           f'1s2p {21.218 - 20.964:.2f} eV</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
