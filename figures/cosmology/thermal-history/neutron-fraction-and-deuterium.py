"""Big Bang nucleosynthesis: neutron fraction and the deuterium bottleneck.

(a) Fraction of nucleons that are neutrons against temperature: in equilibrium, and integrated
with the weak rates n + nu <-> p + e and their relatives (Born approximation with thermal
occupation factors, normalised to a neutron mean life of 878.4 s) in a universe of photons, e+e-
pairs and three neutrino species. (b) Equilibrium ratio of deuterons to free neutrons, for
6.1e-10 nucleons per photon.
Used by content/cosmology/thermal-history/big-bang-nucleosynthesis.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/thermal-history/neutron-fraction-and-deuterium.py
"""
from math import exp, log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 278, 60
Q, ME, B, TAU, ETA, NNU = 1.2933, 0.5110, 2.2246, 878.4, 6.1e-10, 3   # MeV and seconds
MEV, HBARC, C, G = 1.602177e-13, 3.161527e-26, 2.997925e8, 6.6743e-11
KSTOP = 0.075               # end of the solid curve, MeV


def simpson(f, a, b, n=120):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


def fermi(x): return 1 / (1 + exp(x)) if x < 600 else 0.0


def pairs(T):
    """Energy density / T^4 and pressure / T^4 of electrons and positrons."""
    e = lambda y: sqrt(y * y + (ME / T) ** 2)
    return (2 / pi**2 * simpson(lambda y: y * y * e(y) * fermi(e(y)), 0, 40, 200),
            2 / pi**2 / 3 * simpson(lambda y: y**4 / e(y) * fermi(e(y)), 0, 40, 200))


def plasma(T):
    """Neutrino temperature (MeV) and expansion rate (1/s)."""
    u, p = pairs(T)
    tn = T * ((4 * pi**2 / 45 + u + p) / (11 * pi**2 / 45)) ** (1 / 3)
    rho = (pi**2 / 15 + u) * T**4 + NNU * 7 * pi**2 / 120 * tn**4
    return tn, sqrt(8 * pi * G / 3 * rho * MEV**4 / HBARC**3 / C**2)


def weight(q): return sqrt(max(0.0, 1 - (ME / (Q + q)) ** 2)) * ((Q + q) * q) ** 2


NORM = 1 / (TAU * simpson(weight, ME - Q, 0, 2000))


def rates(T, tn):
    """Rates per nucleon of n -> p and p -> n, from integrals over the neutrino energy."""
    far = 30 * T
    spans = ((-Q - ME - far, -Q - ME), (ME - Q, 0), (0, far))
    return [NORM * sum(simpson(lambda q: weight(q) * fermi(s * q / tn) * fermi(-s * (Q + q) / T), a, b)
                       for a, b in spans) for s in (1, -1)]


def deuteron(T):
    """Equilibrium n_D / n_n with 87% of the nucleons free protons."""
    photons = 2 * 1.2020569 / pi**2 * T**3
    return 0.87 * ETA * photons * 0.75 * (2 * pi * 1875.61 / (939.57 * 938.27 * T)) ** 1.5 * exp(B / T)


def equilibrium(T): return fermi(Q / T)


# --- integrate dX/dt = -(up) X + (down)(1 - X), exactly over each small step ---
N = 160
T, X = 10.0, equilibrium(10.0)
tn, hub = plasma(T)
t, curve = 1 / (2 * hub), [(T, X)]
for i in range(1, N + 1):
    T2 = 10 * (KSTOP / 10) ** (i / N)
    tn2, hub2 = plasma(T2)
    dt = log(tn / tn2) * 0.5 * (1 / hub + 1 / hub2)
    a, b = rates(sqrt(T * T2), sqrt(tn * tn2))
    X = b / (a + b) + (X - b / (a + b)) * exp(-(a + b) * dt)
    t, T, tn, hub = t + dt, T2, tn2, hub2
    curve.append((T, X))
    if i % 20 == 0:
        print(f"kT = {T:.3f} MeV  t = {t:.3g} s  neutron fraction = {X:.4f}  n/p = {X / (1 - X):.4f}")


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) Neutrons among nucleons", "start"),
       text(372, 20, "(b) Deuterons per free neutron", "start")]

# --- (a), temperature falling to the right ---
L, R, VM = 56, 330, 0.5
def px(T): return L + log10(10 / T) / log10(10 / 0.05) * (R - L)
def py(v): return Y0 - v / VM * (Y0 - Y1)


out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for T in (10, 3, 1, 0.3, 0.1):
    out.append(f'<path d="M{px(T):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(T), Y0 + 20, f"{T:g}"))
for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, f"{v:g}", "end"))
out.append(line([(px(T), py(equilibrium(T))) for T in (10 * 0.005 ** (i / 60) for i in range(61))], RED, "7 4"))
out.append(line([(px(T), py(x)) for T, x in curve[::3]] + [(px(curve[-1][0]), py(curve[-1][1]))], BLUE))
T, x = curve[-1]
out.append(f'<circle cx="{px(T):.1f}" cy="{py(x):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(text(px(0.62), py(0.235), "real rates", "start", BLUE))
out.append(text(px(1.05), py(0.075), "equilibrium", "end", RED))
out.append(text(px(0.055), py(0.36), "helium forms", "end"))
out.append(f'<path d="M{px(T):.1f} {py(0.345):.1f}V{py(x) - 9:.1f}m-3.5 -7l3.5 7l3.5 -7" fill="none" stroke="{INK}"/>')
out.append(text((L + R) / 2, Y0 + 44, "thermal energy kT / MeV"))
out.append(text(0, 0, "neutron fraction", extra=f' transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)"'))

# --- (b) ---
L, R, VA, VB = 432, 656, -13, 3
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
def px(T): return L + log10(2 / T) / log10(2 / 0.05) * (R - L)
def py(v): return Y0 - (v - VA) / (VB - VA) * (Y0 - Y1)


out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for T in (2, 1, 0.5, 0.2, 0.1, 0.05):
    out.append(f'<path d="M{px(T):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(T), Y0 + 20, f"{T:g}"))
for v in (-12, -8, -4, 0):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>'
               + text(L - 7, py(v) + 4, "1" if v == 0 else "10" + str(v).translate(SUP), "end"))
out.append(line([(px(T), py(log10(deuteron(T)))) for T in (2 * 0.0285 ** (i / 80) for i in range(81))
                 if log10(deuteron(T)) < VB], BLUE))
out.append(f'<path d="M{L} {py(0):.1f}H{R}" stroke="{INK}" stroke-dasharray="1 4"/>')
out.append(text(px(0.13), py(-5.1), "deuterium", "end"))
out.append(text(px(0.13), py(-5.1) + 16, "bottleneck", "end"))
out.append(text((L + R) / 2, Y0 + 44, "thermal energy kT / MeV"))
out.append(text(0, 0, "equilibrium ratio", extra=f' transform="translate({L - 52} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
