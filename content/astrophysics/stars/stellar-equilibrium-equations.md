---
id: astrophysics/stars/stellar-equilibrium-equations
title: Stellar equilibrium equations
summary: The coupled equations of hydrostatic equilibrium, mass conservation, energy generation and energy transport that determine stellar interiors.
prerequisites: [astrophysics/stars/stellar-structure]
tags: [astrophysics, stars, hydrostatic-equilibrium, energy-transport, opacity, convection]
aliases: [equazioni di equilibrio stellare, equazioni di struttura stellare]
references:
  - title: Stellar structure
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stellar_structure
    license: CC-BY-SA-4.0
    note: Checked the set of four equations and their boundary conditions, opacity in radiative transport, mixing length theory, and which stars have convective cores or envelopes.
  - title: Standard solar model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Standard_Solar_Model
    license: CC-BY-SA-4.0
    note: Checked that solar models adjust the helium abundance and mixing length to match the Sun's luminosity and radius, and that the core is radiative with convection near the surface.
  - title: Kramers' opacity law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kramers%27_opacity_law
    license: CC-BY-SA-4.0
    note: Checked the bound-free and electron scattering opacities used in the example, their coefficients, and the correction factor t between 1 and 100.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Tell a physicist the mass and chemical composition of a star, and they can work out its radius, brightness, central temperature and surface colour. This works because a star has very little freedom. At every depth its gas must hold up the weight above, and must pass outwards exactly the energy produced below. Written down, these demands become four differential equations. The [stellar structure](stellar-structure.md) page derived the mechanical half and drew consequences from it. This page completes the set with the flow of energy and shows how the four equations together fix the star.

## The four equations

At distance $r$ from the centre let $m(r)$ be the enclosed mass, $P(r)$ the pressure, $T(r)$ the temperature and $L(r)$ the **luminosity**, the net power crossing the sphere of radius $r$, in watts. For a spherical star that changes slowly,

$$
\frac{\dd m}{\dd r} = 4\pi r^2\rho \qquad\text{(mass conservation)}
$$

$$
\frac{\dd P}{\dd r} = -\frac{Gm\rho}{r^2} \qquad\text{(hydrostatic equilibrium)}
$$

$$
\frac{\dd L}{\dd r} = 4\pi r^2\rho\,\varepsilon \qquad\text{(energy generation)}
$$

$$
\frac{\dd T}{\dd r} = -\frac{3\kappa\rho L}{16\pi a_\text{rad}c\,r^2T^3} \qquad\text{(energy transport by radiation)}
$$

Here $G$ is the gravitational constant, $c$ the speed of light, $a_\text{rad} = 7.566\times10^{-16}\unit{J\,m^{-3}K^{-4}}$ the radiation constant, $\varepsilon$ the energy released per unit mass and time ($\mathrm{W/kg}$) and $\kappa$ the **opacity** ($\mathrm{m^2/kg}$), the absorbing and scattering area that a kilogram of gas presents to light. Where convection carries the energy, the last equation is replaced, as explained below.

Three functions describing matter close the system: the equation of state $\rho(P, T)$, the opacity $\kappa(\rho, T)$ and the burning rate $\varepsilon(\rho, T)$. All three also depend on composition. This is where atomic and nuclear physics enter.

## Deriving the energy equations

**Generation.** The shell between $r$ and $r + \dd r$ has mass $4\pi r^2\rho\,\dd r$ and releases the power $4\pi r^2\rho\,\varepsilon\,\dd r$. In a steady state the shell does not store energy, so what leaves exceeds what enters by just this amount: $L(r + \dd r) - L(r) = 4\pi r^2\rho\,\varepsilon\,\dd r$. Dividing by $\dd r$ gives the third equation. Neutrinos escape directly, so their energy is left out of $\varepsilon$. When a star contracts or expands, the heat its gas gives up or absorbs must be added.

**Radiative transport.** Stellar gas is extremely opaque. A photon travels a mean free path $1/\kappa\rho$, a fraction of a millimetre in the deep interior, before being absorbed or scattered. Locally the radiation is therefore almost perfect blackbody radiation, with pressure

$$
P_\text{rad} = \frac13a_\text{rad}T^4 .
$$

It differs from it by a slight excess of photons moving outwards, which carries the flux $F = L/4\pi r^2$. Consider the momentum of this radiation. Light carrying a power $F$ per unit area carries momentum $F/c$ per unit area and time. A layer of thickness $\dd r$ and unit area has mass $\rho\,\dd r$ and presents the area $\kappa\rho\,\dd r$, so it intercepts the fraction $\kappa\rho\,\dd r$ of the flux and absorbs momentum at the rate $\kappa\rho F\,\dd r/c$. In a steady state that momentum is supplied by the difference in radiation pressure across the layer:

$$
\frac{\dd P_\text{rad}}{\dd r} = -\frac{\kappa\rho F}{c}.
$$

With $\dd P_\text{rad}/\dd r = \frac43a_\text{rad}T^3\,\dd T/\dd r$ and $F = L/4\pi r^2$,

$$
\frac{\dd T}{\dd r} = -\frac{3\kappa\rho}{4a_\text{rad}cT^3}\,\frac{L}{4\pi r^2},
$$

which is the fourth equation. The temperature gradient behaves like a voltage pushing the luminosity through the resistance of the gas. More luminosity or more opacity demands a steeper gradient.

## When convection takes over

If the gradient needed is too steep, the gas becomes unstable and starts to boil. The argument is the one used for rising air in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md): a blob displaced upwards expands and cools adiabatically, and keeps rising if it stays hotter than its surroundings.

Measure gradients by $\nabla = \dd\ln T/\dd\ln P$. Divide the transport equation by $T$ and the hydrostatic equation by $P$, and take the ratio. The density and radius cancel, leaving the gradient that radiation would need:

$$
\nabla_\text{rad} = \frac{3\kappa LP}{16\pi a_\text{rad}c\,Gm\,T^4}.
$$

For the blob, $PT^{-\gamma/(\gamma-1)}$ is constant in an [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md), where $\gamma$ is the ratio of specific heats, so $\nabla_\text{ad} = (\gamma - 1)/\gamma$. That is $0.4$ for an ionised monatomic gas with $\gamma = \frac53$. The **Schwarzschild criterion** says:

- if $\nabla_\text{rad} < \nabla_\text{ad}$, the layer is stable and radiation carries the energy;
- if $\nabla_\text{rad} > \nabla_\text{ad}$, the layer convects.

In the deep interior convection is so efficient that the true gradient exceeds $\nabla_\text{ad}$ by a tiny amount, and the fourth equation becomes $\frac{\dd T}{\dd r} = \nabla_\text{ad}\frac TP\frac{\dd P}{\dd r}$. Near the surface it is less efficient, and there is no exact theory. Models use the *mixing length* recipe, with a parameter adjusted to fit the Sun.

## Boundary conditions and what they determine

Four first-order equations need four conditions. Two hold at the centre, $m = 0$ and $L = 0$ at $r = 0$. Two hold at the surface $r = R$, in the simplest form $P \approx 0$ and $T \approx 0$ compared with the interior. More precisely, $T$ there equals the effective temperature, defined by $L = 4\pi R^2\sigma T_\text{eff}^4$ with $\sigma$ the Stefan-Boltzmann constant.

Because the conditions sit at both ends, one cannot simply start at the centre and integrate outwards. One guesses the central pressure and temperature, the radius and the luminosity, integrates from both ends, and corrects the guesses until the two solutions meet. The mass is the only free number: given $M$ and the composition at every depth, everything else follows. This statement, the *Vogt-Russell theorem*, is a very good working rule, not a strict mathematical theorem, since special cases with more than one solution are known.

![Left: solution of the four equations for a uniform star of one solar mass. The luminosity (dashed) is complete within a third of the radius, while the enclosed mass (solid) grows further out and the temperature (dotted) falls throughout. Right: gradient that radiation would need, against enclosed mass. The star of 5 solar masses (dashed) exceeds 0.4 in its inner quarter by mass, so its core convects; the star of 1 solar mass (solid) stays just below](../../../figures/astrophysics/stars/four-equations-solved.svg)

## Worked example: a computed star

The figure was made in this way, for a gas with mass fractions $X = 0.70$ of hydrogen and $Z = 0.02$ of elements heavier than helium. The matter is described by textbook approximations. With $T_9 = T/10^9\unit{K}$, $\rho$ in $\mathrm{kg/m^3}$ and $T$ in kelvins,

$$
\varepsilon = \rho\,T_9^{-2/3}\left[2.4\times10^{-3}X^2e^{-3.38/T_9^{1/3}} + 4.4\times10^{18}XZ\,e^{-15.2/T_9^{1/3}}\right]\unit{W/kg},
$$

$$
\kappa = 0.02\,(1 + X) + \frac{4.34\times10^{21}}{t}\,Z(1 + X)\,\rho\,T^{-7/2}\quad\text{in }\mathrm{m^2/kg}.
$$

The two terms of $\varepsilon$ are the ways of fusing hydrogen: the proton-proton chain, and the CNO cycle, in which carbon, nitrogen and oxygen act as catalysts. The two terms of $\kappa$ are scattering on free electrons and absorption by the electrons still bound to heavy ions (*Kramers' law*).

**What was tuned.** The factor $t$ corrects Kramers' law for details of the atoms. It varies between about 1 and 100 with density and temperature. Here it is replaced by a single number, chosen so that the model of $1\,M_\odot$ shines with exactly $1\,L_\odot$, which takes $t = 10.2$. The model therefore does not predict the Sun's luminosity: that was put in. Everything else is a result.

**The solution.** It has $R = 0.86\,R_\odot$, $T_c = 1.46\times10^7\unit{K}$ and $P_c = 1.8\times10^{16}\unit{Pa}$. The radius is too small partly because the model leaves out the changes that burning has made to the Sun's core: the Sun has grown since it began to burn hydrogen.

**Checking one layer.** Where half the mass is enclosed, the solution gives $r = 1.75\times10^8\unit{m}$, $P = 2.69\times10^{15}\unit{Pa}$, $T = 8.0\times10^6\unit{K}$, $\rho = 2.5\times10^4\unit{kg/m^3}$, $\kappa = 0.283\unit{m^2/kg}$ and $L = 0.983\,L_\odot = 3.76\times10^{26}\unit{W}$. The transport equation gives

$$
\left|\frac{\dd T}{\dd r}\right| = \frac{3\times0.283\times2.5\times10^4\times3.76\times10^{26}}{16\pi\times7.566\times10^{-16}\times2.998\times10^8\times(1.75\times10^8)^2\times(8.0\times10^6)^3} = 0.045\unit{K/m}.
$$

This is a gentle slope: over one mean free path, $1/\kappa\rho = 0.14\unit{mm}$, the temperature changes by $6\times10^{-6}\unit{K}$, so treating the radiation as locally blackbody is well justified. In logarithmic form $\nabla_\text{rad} = 0.28 < 0.4$, and the layer is radiative.

**Changing the mass.** At $5\,M_\odot$ the same program, with the same $t$, gives $L = 800\,L_\odot$, $R = 2.1\,R_\odot$ and $T_c = 2.7\times10^7\unit{K}$. At that temperature the CNO cycle, whose rate rises very steeply with $T$, dominates. Energy release is concentrated near the centre, $L/m$ is large there, and the core convects.

## Why massive stars are so bright

The equations also give scaling laws. Replace each derivative by a ratio of typical values, for stars of similar shape. Hydrostatic equilibrium gives $P \propto M^2/R^4$, and the ideal gas law with $\rho \propto M/R^3$ gives $T \propto \mu P/\rho \propto \mu M/R$, with $\mu$ the mean particle mass. The transport equation, solved for $L$, gives

$$
L \propto \frac{R\,T^4}{\kappa\rho} \propto \frac{R\,(\mu M/R)^4}{\kappa\,M/R^3} = \frac{\mu^4M^3}{\kappa}.
$$

The radius cancels, and so does any mention of nuclear reactions. The luminosity is set by how fast radiation leaks out; the core adjusts its temperature until burning supplies it. With constant $\kappa$, $5\,M_\odot$ would give a factor $125$. The computed factor of $800$ is larger mainly because hotter and thinner gas is also more transparent: the Kramers term varies as $\rho T^{-7/2}$.

The program confirms the point about nuclear reactions. Doubling both burning rates in the model of $1\,M_\odot$ does not double $L$; it lowers it by $5\%$. The star simply settles with a cooler centre, $1.32\times10^7\unit{K}$. Halving the Kramers term, by contrast, raises $L$ by $83\%$.

## Checks and limits

- **Dimensions.** $\kappa\rho$ is $\mathrm{m^{-1}}$, $L/r^2$ is $\mathrm{W/m^2}$ and $a_\text{rad}cT^3$ is $\mathrm{W\,m^{-2}K^{-1}}$, so the transport equation gives $\mathrm{K/m}$.
- **Transparent gas.** As $\kappa \to 0$ the gradient vanishes. The derivation itself fails once the mean free path is no longer small, as in the atmosphere.
- **Outside the core.** Where $\varepsilon = 0$, $L$ is constant, as the figure shows.
- **What the example leaves out.** Its rates and opacity are approximate, one opacity constant is fitted to the Sun, its composition is uniform and its surface is simplified. In particular it misses the Sun's convective envelope, caused by the high opacity of partly ionised gas in the cool outer layers.

## Common mistakes

- **Thinking fusion sets the luminosity.** Mass, composition and opacity do, as the scaling shows. Fusion decides how long the star can keep it up.
- **Confusing $L(r)$ with the surface luminosity.** $L(r)$ grows from zero at the centre to the full value at the edge of the burning region.
- **Assuming convection wherever the gas is hot.** What counts is the gradient needed, $\nabla_\text{rad}$, compared with $\nabla_\text{ad}$.
- **Reading equilibrium as permanence.** Burning changes the composition, and the solution drifts with it. A sequence of such solutions is *stellar evolution*.

## Connections

The page extends [stellar structure](stellar-structure.md); the opaque-gas limit used here follows from [radiative transfer](../radiative-processes/radiative-transfer.md). *Stellar nucleosynthesis* explains where $\varepsilon$ comes from, *stellar atmospheres* replaces the crude surface condition, and the *main sequence* is the family of solutions obtained by varying the mass.
