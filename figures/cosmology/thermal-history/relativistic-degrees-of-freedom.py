"""Effective number of relativistic degrees of freedom g*(T) in the Standard Model.

Each species of mass m and internal degrees of freedom g contributes g times the ratio of
its thermal energy density (Bose-Einstein or Fermi-Dirac, zero chemical potential) to that
of a massless boson at the same temperature, so that a massless fermion counts 7/8 per
degree of freedom. Above T_QCD = 150 MeV quarks and gluons are free; below it only the
three pions remain (heavier hadrons are left out). The quark-hadron change is drawn as a
sharp step, standing in for the smooth crossover found in lattice QCD. Neutrinos decouple
at about 1 MeV; afterwards their temperature T_nu follows from entropy conservation in the
photon-electron plasma (instantaneous decoupling), and they count with weight (T_nu/T)^4.
Masses in GeV from the Particle Data Group, rounded.
Used by content/cosmology/thermal-history/early-universe-thermodynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/thermal-history/relativistic-degrees-of-freedom.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
T_QCD = 0.150
# (name, mass in GeV, g, fermion?, exists above / below / both QCD)
SPECIES = [
    ("photon", 0.0, 2, False, "both"), ("gluons", 0.0, 16, False, "above"),
    ("W", 80.4, 6, False, "both"), ("Z", 91.2, 3, False, "both"), ("Higgs", 125.0, 1, False, "both"),
    ("top", 173.0, 12, True, "above"), ("bottom", 4.18, 12, True, "above"),
    ("charm", 1.27, 12, True, "above"), ("strange", 0.095, 12, True, "above"),
    ("down", 0.0047, 12, True, "above"), ("up", 0.0022, 12, True, "above"),
    ("tau", 1.777, 4, True, "both"), ("muon", 0.1057, 4, True, "both"),
    ("pions", 0.137, 3, False, "below"),
]
M_E = 0.000511
N_NU = 6  # three neutrino species, particle + antiparticle, one helicity each


def thermal(x, fermion, kind):
    """Energy (kind='rho') or entropy (kind='s') density relative to a massless boson, x = m/T."""
    if x > 40:
        return 0.0
    sign = 1.0 if fermion else -1.0
    num, h = 0.0, 0.02
    for i in range(1, 2000):
        u = i * h
        e = math.sqrt(u * u + x * x)
        occ = 1.0 / (math.exp(e) + sign)
        if kind == "rho":
            num += u * u * e * occ
        else:
            num += u * u * (e + u * u / (3 * e)) * occ
    num *= h
    norm = math.pi ** 4 / 15 if kind == "rho" else 4 * math.pi ** 4 / 45
    return num / norm


def g_star(T, kind="rho"):
    total = 0.0
    for _, m, g, ferm, phase in SPECIES:
        if phase == "above" and T < T_QCD or phase == "below" and T >= T_QCD:
            continue
        total += g * thermal(m / T, ferm, kind)
    total += 4 * thermal(M_E / T, True, kind)                       # electrons and positrons
    if T > 0.001:
        total += N_NU * 7 / 8                                       # neutrinos still coupled
    else:
        gs_ge = 2 + 4 * thermal(M_E / T, True, "s")                 # photon-electron entropy
        r = (gs_ge / (2 + 4 * 7 / 8)) ** (1 / 3)                    # T_nu / T
        total += N_NU * 7 / 8 * (r ** 4 if kind == "rho" else r ** 3)
    return total


W, H = 700, 340
X0, X1, Y0, Y1 = 70, 660, 280, 30
LT_HI, LT_LO = 3.0, -5.0      # log10 of T in GeV, plotted from hot (left) to cold (right)
G_MAX = 120
gx = lambda lt: X0 + (X1 - X0) * (LT_HI - lt) / (LT_HI - LT_LO)
gy = lambda g: Y0 - (Y0 - Y1) * g / G_MAX


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(X0, Y0, X1 + 6, Y0), seg(X0, Y0, X0, Y1 - 6)]
labels = {3: "1 TeV", 0: "1 GeV", -3: "1 MeV", -5: "10 keV"}
for lt in range(-5, 4):
    parts.append(seg(gx(lt), Y0, gx(lt), Y0 + 4))
    if lt in labels:
        parts.append(text(gx(lt), Y0 + 17, labels[lt], INK, 11))
for g in (0, 20, 40, 60, 80, 100, 120):
    parts += [seg(X0 - 4, gy(g), X0, gy(g)), text(X0 - 8, gy(g) + 4, str(g), INK, 11, "end")]
parts += [text((X0 + X1) / 2, Y0 + 38, "temperature k_B T (the universe cools from left to right)", INK, 12),
          text(X0 - 40, (Y0 + Y1) / 2, "effective degrees of freedom", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 40} {(Y0 + Y1) / 2})"')]
for kind, colour, dash, width in (("s", BLUE, "6 3", 1.6), ("rho", RED, "", 2.0)):
    pts, lt = [], LT_HI
    while lt >= LT_LO - 1e-9:
        T = 10 ** lt
        if abs(T - T_QCD) / T_QCD < 0.002:
            lt -= 0.04
            continue
        pts.append(f"{gx(lt):.0f},{gy(g_star(T, kind)):.1f}")
        if lt > math.log10(T_QCD) and lt - 0.04 < math.log10(T_QCD):   # vertical step at T_QCD
            pts.append(f"{gx(math.log10(T_QCD)):.0f},{gy(g_star(T_QCD * 1.0001, kind)):.1f}")
            pts.append(f"{gx(math.log10(T_QCD)):.0f},{gy(g_star(T_QCD * 0.9999, kind)):.1f}")
        lt -= 0.04
    d = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>')
# Annotations.
parts += [text(gx(2.6), gy(106.75) - 8, "106.75: all of the Standard Model", INK, 11, "start"),
          text(gx(math.log10(T_QCD)) + 6, gy(70), "quark–hadron", INK, 11, "start"),
          text(gx(math.log10(T_QCD)) + 6, gy(70) + 14, "transition", INK, 11, "start"),
          text(gx(-3) + 4, gy(10.75) - 8, "10.75: γ, e±, ν", INK, 11, "middle"),
          text(gx(-4.5), gy(3.91) - 30, "3.91 (s)", BLUE, 11, "middle"),
          text(gx(-4.5), gy(3.91) - 14, "3.36 (ρ)", RED, 11, "middle")]
lx, ly = X1 - 210, Y1 + 30
parts += [seg(lx, ly, lx + 24, ly, RED, 2.0), text(lx + 30, ly + 4, "g* (energy density)", RED, 12, "start"),
          seg(lx, ly + 20, lx + 24, ly + 20, BLUE, 1.6, "6 3"), text(lx + 30, ly + 24, "g*s (entropy density)", BLUE, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")

if __name__ == "__main__":
    for T in (1000, 1, 0.2, 0.1, 0.01, 0.001, 0.0001, 0.00001):
        print(T, round(g_star(T), 3), round(g_star(T, "s"), 3))
