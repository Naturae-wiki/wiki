---
id: materials-engineering/ceramics-polymers-composites/engineering-ceramics
title: "Engineering ceramics"
summary: "Sintering, brittleness and flaw size, Weibull statistics of strength, and toughening of zirconia."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics, materials-engineering/mechanical-behaviour/classes-of-engineering-materials]
tags: [ceramics, sintering, weibull-statistics, fracture-toughness, zirconia]
aliases: ["ceramici strutturali", "statistica di Weibull", "sinterizzazione dei ceramici"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Zirconia toughened alumina"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Zirconia_toughened_alumina
    license: CC-BY-SA-4.0
    note: "Checked: stress at a crack tip turns tetragonal zirconia into monoclinic, the volume expansion opposes the crack, fracture toughness 5 to 7 MPa m^1/2. Not a source for the Weibull part."
---

Break thirty identical steel bars and they fail at nearly the same stress. Break thirty identical alumina bars and one may fail at half the stress of another. Nothing went wrong in the test. A ceramic breaks from its worst flaw, a pore or a scratch often smaller than a hair is wide, and each bar has a different worst flaw. The strength of a ceramic is therefore not a single number but a **distribution**. Designing with ceramics means controlling the flaws when the part is made, accepting a probability of failure when it is sized, and, where possible, giving the material a way to resist cracks.

## Sintering: making a solid from powder

Alumina melts at about $2050\unit{°C}$ and cannot be forged, so most ceramic parts start as fine powder. The powder is pressed into shape, giving a *green body* that is about $40\%$ empty space, and heated below its melting point. This is **sintering**. The grains join and the pores shrink, driven by the reduction of surface energy. A curved surface of energy $\gamma_s$ (in $\mathrm{J/m^2}$) and radius $r$ exerts a pressure

$$
p = \frac{2\gamma_s}{r} ,
$$

as in [surface tension](../../fluid-dynamics/fluid-statics/surface-tension.md). With $\gamma_s = 1\unit{J/m^2}$ and $r = 0.5\unit{\mu m}$ this is $4\unit{MPa}$. Atoms move by [diffusion](../microstructure-and-metals/solid-state-diffusion.md) from the contacts between grains into the pores, and the centres of the grains approach. Finer powder gives a larger driving pressure and shorter paths, so it sinters faster.

**Shrinkage.** Let the relative density (solid volume over total volume) go from $\rho_0$ to $\rho_1$. The solid volume is conserved, so the total volume changes by the factor $\rho_0/\rho_1$. If all directions shrink equally, each length is multiplied by its cube root:

$$
\frac{\Delta L}{L_0} = \left(\frac{\rho_0}{\rho_1}\right)^{1/3} - 1 .
$$

From $\rho_0 = 0.60$ to $\rho_1 = 0.98$ this is $-0.151$: every length shrinks by $15\%$. The mould must be made larger, and uneven packing causes warping or cracks. The last pores are also flaws. Holding the part hot for longer removes some of them but makes the grains grow, which usually lowers the strength.

## Brittleness and flaw size

In most ceramics dislocations hardly move at room temperature, so the stress at a crack tip is not relieved by plastic flow. For a crack of depth $a$ at a surface, [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) gives the breaking stress

$$
\sigma_f = \frac{K_{Ic}}{1.12\sqrt{\pi a}} ,
$$

with $K_{Ic}$ the fracture toughness, in $\mathrm{MPa\,m^{1/2}}$. For alumina take $K_{Ic} = 4\unit{MPa\,m^{1/2}}$. A bar that breaks at $300\unit{MPa}$ had a critical flaw of

$$
a = \frac1\pi\left(\frac{4}{1.12\cdot300}\right)^2\unit{m} = 45\unit{\mu m} .
$$

At $400\unit{MPa}$ it is $25\unit{\mu m}$. Such flaws are hard to find by inspection. In compression a crack is pressed shut, so ceramics carry much more in compression than in tension.

## Weibull statistics

Think of the part as a chain of small volumes under the same tensile stress $\sigma$. The chain breaks when its **weakest link** breaks. Let $P_s(V)$ be the probability that a volume $V$ survives.

1. If flaws are scattered independently, two volumes survive together with probability $P_s(V_1 + V_2) = P_s(V_1)\,P_s(V_2)$.
2. The continuous decreasing function with this property is an exponential: $P_s = e^{-V c(\sigma)}$. Here $c(\sigma)$ is the mean number of flaws per unit volume that are large enough to be critical at the stress $\sigma$.
3. Critical flaws at the stress $\sigma$ are those longer than $a \propto 1/\sigma^2$. If the number of flaws longer than $a$ falls as a power of $a$, then $c$ grows as a power of $\sigma$. Write it as $c = (\sigma/\sigma_0)^m/V_0$.

The probability of failure is then the **Weibull distribution**

$$
P_f = 1 - \exp\left[-\frac{V}{V_0}\left(\frac{\sigma}{\sigma_0}\right)^m\right] ,
$$

for $\sigma \ge 0$. $V_0$ is a chosen reference volume and $\sigma_0$ (in $\mathrm{MPa}$) is the stress at which $1 - e^{-1} = 63\%$ of the specimens of volume $V_0$ have failed. The pure number $m$ is the **Weibull modulus**. A large $m$ means little scatter. Values between about $5$ and $20$ are common for engineering ceramics, while ductile metals would give much larger ones.

**Finding $m$.** For $V = V_0$, take logarithms twice:

$$
\ln\left[-\ln(1 - P_f)\right] = m\ln\sigma - m\ln\sigma_0 .
$$

Measured strengths, ranked from the weakest, should fall on a line of slope $m$. The $i$-th of $N$ specimens is given $P_f = (i - 0.5)/N$.

**Size effect.** Two parts have the same $P_f$ when $V\sigma^m$ is the same, so

$$
\frac{\sigma_2}{\sigma_1} = \left(\frac{V_1}{V_2}\right)^{1/m} .
$$

A larger part is weaker, because it is more likely to contain a large flaw.

![Left: probability of failure for a model alumina with Weibull modulus 10 and scale stress 400 MPa. A volume 100 times larger fails at stresses 37 percent lower. Right: strengths of 30 simulated specimens from this distribution on Weibull axes. The line is the true one. The weakest specimen lies far from it, and a straight line fitted to the points has slope 8.2 instead of 10.](../../../figures/materials-engineering/ceramics-polymers-composites/weibull-strength-and-volume.svg)

## Worked example: from test bar to component

Test bars of volume $V_0$ give $\sigma_0 = 400\unit{MPa}$ and $m = 10$. What stress can a component of volume $100\,V_0$ carry?

- **The bar at $300\unit{MPa}$:** $P_f = 1 - \exp[-(0.75)^{10}] = 5.5\%$.
- **The component at $300\unit{MPa}$:** $P_f = 1 - \exp[-100\,(0.75)^{10}] = 99.6\%$. The same stress is now almost certain to break it.
- **Scale stress of the component:** $400\cdot100^{-1/10} = 252\unit{MPa}$.
- **Stress for one failure in a million:** for small $P_f$ the exponential gives $P_f \approx (\sigma/252)^{10}$, so $\sigma = 252\cdot(10^{-6})^{1/10} = 252\cdot0.251 = 63\unit{MPa}$.

A material that "has a strength of $400\unit{MPa}$" may be loaded only to $63\unit{MPa}$. This also shows the value of a **proof test**: each part is briefly loaded above the service stress, and the weak ones break before delivery.

*Checks.* The exponent contains only ratios, so it has no units. For $\sigma \to 0$, $P_f \to 0$, and for $\sigma \to \infty$, $P_f \to 1$. For $m \to \infty$ the curve becomes a step at $\sigma_0$ and the size effect vanishes: this is the ordinary picture of a material with one definite strength.

## Toughening with zirconia

The other route is to raise $K_{Ic}$. Zirconia, $\mathrm{ZrO_2}$, is tetragonal at high temperature. When pure, it becomes monoclinic on cooling and expands by about $4\%$ in volume, enough to crack a solid piece. Small amounts of yttria and a fine grain size can keep the tetragonal form at room temperature, in a metastable state.

The high tension near a crack tip then triggers the change. Transformed grains expand, but the surrounding material holds them in. The zone they form is left in compression, and as the crack advances into it, this compression squeezes its faces together. The crack tip feels a smaller stress intensity than the one applied. This is **transformation toughening**. For a zone of half-height $h$ a standard elastic model, quoted here without proof, gives

$$
\Delta K \approx \frac{0.22\,E\,f\,e_V\sqrt h}{1 - \nu} ,
$$

where $E$ is Young's modulus, $\nu$ Poisson's ratio, $f$ the volume fraction that transforms and $e_V$ its expansion. For alumina containing zirconia, take $E = 330\unit{GPa}$, $\nu = 0.25$, $f = 0.15$, $e_V = 0.04$ and $h = 5\unit{\mu m}$. Then $\Delta K = 1.3\unit{MPa\,m^{1/2}}$. The toughness rises from $4$ to $5.3$, and for the same flaw the strength rises by the same $32\%$, for example from $300$ to $397\unit{MPa}$.

The effect weakens on heating, because the tetragonal form becomes stable and no longer transforms. In warm, humid conditions some yttria-stabilised zirconias also transform slowly at the surface and lose strength.

## Common mistakes and limits

- **Quoting a mean strength without $m$ and the volume.** The mean says little about the rare weak part.
- **Mixing test types.** A bent bar has its highest tension in a small region, so it appears stronger than the same bar in pure tension. For a stress that varies in space, $V\sigma^m$ is replaced by the integral of $\sigma^m$ over the volume in tension.
- **Trusting a small sample.** Thirty specimens say nothing direct about one failure in a million. The estimate relies on extending the straight line, and it fails if another kind of flaw takes over. When flaws come from surface grinding, area replaces volume.
- **Forgetting time and temperature.** Moisture lets cracks grow slowly under a constant load. A sudden cooling by $\Delta T$ can create a tension up to $E\alpha\,\Delta T/(1 - \nu)$, with $\alpha$ the thermal expansion coefficient. For alumina with $E = 380\unit{GPa}$, $\alpha = 8\times10^{-6}\unit{K^{-1}}$ and $\nu = 0.3$, about $70\unit{K}$ is enough to reach $300\unit{MPa}$ in the most severe case.

The position of ceramics among other solids is described in [classes of engineering materials](../mechanical-behaviour/classes-of-engineering-materials.md). Placing brittle fibres in a tougher matrix, so that one broken fibre does not break the part, leads to [fibre composites](fibre-composites.md).
