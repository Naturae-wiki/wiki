---
id: solar-physics/solar-interior/standard-solar-model
title: The standard solar model
summary: The calibrated model of the Sun's structure and evolution, built from the stellar structure equations and adjusted to match today's luminosity, radius, age and surface composition.
prerequisites: [solar-physics/solar-interior/the-sun-as-a-star, astrophysics/stars/stellar-equilibrium-equations]
tags: [solar-physics, solar-interior, stellar-models, calibration]
aliases: [modello solare standard]
references:
  - title: Solar structure and evolution
    author: Jørgen Christensen-Dalsgaard
    url: https://doi.org/10.1007/s41116-020-00028-3
    license: CC-BY-4.0
    note: Used the equations, calibration method and derivatives, Model S values, tests against oscillations and neutrinos, and the effect of revised abundances. Figure data from its published model files.
  - title: "Astronomy 2e, The Solar Interior: Theory"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59887/index.cnxml
    license: CC-BY-4.0
    note: Checked the overall picture of a computed solar interior, the central temperature and density, and the depth at which convection begins.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nobody can lower a thermometer into the Sun, yet textbooks give its central temperature to three figures. The number comes from a calculation. Take a ball of gas with the Sun's mass, let it burn hydrogen for the Sun's age, and follow its structure step by step with the laws of physics. If the ball ends up with the Sun's present brightness and size, its interior is our best description of the real one. Such a calculation is called a **standard solar model**. It is less a single result than a recipe: a set of agreed simplifications, the best available physics of hot gas, and a few adjustable numbers tuned until the outside matches.

## What goes into the model

The mechanical and thermal structure obeys the four [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md) for the enclosed mass $m$, pressure $P$, luminosity $L$ and temperature $T$ at distance $r$ from the centre. Three functions of matter close them: the equation of state, the opacity $\kappa$ (the area that a kilogram of gas presents to radiation) and the rate $\varepsilon$ of nuclear energy release per kilogram. In a solar model these come from extensive atomic and nuclear calculations and laboratory data, usually as tables.

A model of the Sun needs a fifth equation, because the Sun has a history. Let $X_i$ be the mass fraction of element $i$. It changes with time for two reasons:

$$
\frac{\partial X_i}{\partial t} = \mathcal R_i + \frac{1}{r^2\rho}\frac{\partial}{\partial r}\left[r^2\rho\left(D_i\frac{\partial X_i}{\partial r} + V_iX_i\right)\right].
$$

The term $\mathcal R_i$ is the net rate at which nuclear reactions make the element. The second term is the transport of atoms: $D_i$ is a diffusion coefficient ($\mathrm{m^2/s}$), which smooths differences, and $V_i$ a settling speed ($\mathrm{m/s}$, positive inwards for sinking elements), since helium and heavier elements slowly sink through hydrogen. The bracket is the inward mass flow of the element per unit solid angle, so its derivative divided by $r^2\rho$ is the gain per unit mass.

The word *standard* refers to what is left out. The model is spherical, keeps its mass, has no direct effects of rotation or magnetic fields, treats convection with a simple recipe, and mixes gas only where it convects. The definition has moved with time: settling was not usually included until about 1995.

## Three knobs and three observations

The Sun is the one star whose mass, age, radius and luminosity are all known accurately and independently. The mass comes from planetary orbits, the age, about $4.57$ billion years, from radioactive dating of meteorites. Mass and age go directly into the calculation. Three other inputs are not known in advance:

- the initial hydrogen fraction $X_0$. Helium cannot be measured reliably in the spectrum of the solar surface, so the split between hydrogen and helium is open;
- the initial fraction $Z_0$ of elements heavier than helium;
- the mixing-length parameter $\alpha$, which sets how efficiently convection carries heat just below the surface.

They are fixed by three observations of the present Sun: its luminosity $L_\text s$, its radius $R$ and the ratio $Z_\text s/X_\text s$ of heavy elements to hydrogen at the surface. Each knob acts mainly on one of them.

**Composition sets the luminosity.** For stars like the Sun, scaling the structure equations with an absorption opacity gives roughly

$$
L \propto \frac{M^{5.5}\mu^{7.5}}{Z(1+X)},
$$

where $\mu$ is the mean mass per particle in atomic mass units. More helium means fewer particles per kilogram, hence a larger $\mu$. The gas must then be hotter to carry the same weight, and it leaks radiation faster. Because of the high power, a small change in $X_0$ is enough to correct the brightness.

**Convection sets the radius.** Larger $\alpha$ means more efficient transport near the surface, so a smaller excess temperature gradient is needed there. The outer envelope is cooler at a given pressure, therefore denser, and the model is smaller.

**Heavy elements** are matched by $Z_0$, which must be a little higher than the surface value today because some have sunk.

## Worked example: turning the knobs

Since the corrections are small, the calibration can be linearised. One runs the evolution, compares the final model with the Sun, and corrects each parameter $p$ using logarithmic derivatives found from earlier runs. For a change in luminosity alone, the review by Christensen-Dalsgaard gives

$$
\frac{\partial\ln X_0}{\partial\ln L_\text s} = -0.137,\qquad
\frac{\partial\ln Z_0}{\partial\ln L_\text s} = -0.111,\qquad
\frac{\partial\ln\alpha}{\partial\ln L_\text s} = 1.15 .
$$

His widely used *Model S*, evolved for $4.60$ billion years, was tuned to $L_\text s = 3.846\times10^{26}\unit{W}$ and needed $X_0 = 0.70911$, $Z_0 = 0.01963$ and $\alpha = 1.990$. Later satellite data lowered the luminosity to $3.828\times10^{26}\unit{W}$. How must the model change? First,

$$
\delta\ln L_\text s = \ln\frac{3.828}{3.846} = -0.00469 .
$$

Then $\delta\ln X_0 = (-0.137)(-0.00469) = 6.4\times10^{-4}$, so

$$
X_0 = 0.70911\times(1 + 6.4\times10^{-4}) = 0.70957,
$$

with $Z_0 = 0.01964$ and $\alpha = 1.990\times(1 - 0.0054) = 1.979$. A full recalculation in the same review finds $X_0 = 0.70957$ and $Z_0 = 0.01964$. The signs make sense: a slightly fainter Sun needs slightly less helium. In practice five to seven such rounds match the observations to one part in ten million.

## What the model says

![Left: temperature, density, enclosed mass and luminosity in Model S, each as a fraction of its largest value. The dotted vertical line marks the base of the convection zone. Right: hydrogen mass fraction at the start (dashed) and today (solid). Burning has lowered it in the core, while the sinking of helium has raised it slightly in the convection zone.](../../../figures/solar-physics/solar-interior/solar-model-profiles.svg)

At the centre Model S has $T_\text c = 1.567\times10^7\unit{K}$, density $1.54\times10^5\unit{kg/m^3}$ and a hydrogen fraction that has fallen from $0.709$ to $0.338$. Half of the luminosity is produced inside $0.106\,R$ and $99\%$ inside $0.256\,R$. Radiation carries the energy out to $0.712\,R$, and convection takes over from there. The convection zone fills $64\%$ of the volume but holds only $2.5\%$ of the mass.

**A check by hand.** The ideal gas law must link these numbers. For fully ionised gas, $1/\mu \approx 2X + \frac34Y + \frac12Z$, where $Y = 1 - X - Z$ is the helium fraction. With $X = 0.338$ and $Z = 0.020$ this gives $\mu = 0.857$, and

$$
P_\text c = \frac{\rho_\text ck_\text BT_\text c}{\mu m_\text u} = \frac{1.539\times10^5\times1.381\times10^{-23}\times1.567\times10^7}{0.857\times1.661\times10^{-27}} = 2.34\times10^{16}\unit{Pa}.
$$

The full model has $2.35\times10^{16}\unit{Pa}$. The small remainder comes from radiation pressure and from corrections to the ideal gas.

## The Sun has been getting brighter

The model also gives the past. Averaged over the whole mass, burning has lowered the hydrogen fraction in Model S from $0.709$ to $0.671$, which raises $\mu$ from $0.613$ to $0.631$. Put into the scaling law, with $Z$ unchanged,

$$
\frac{L_\text{now}}{L_\text{start}} \approx \left(\frac{0.631}{0.613}\right)^{7.5}\frac{1.709}{1.671} = 1.27 .
$$

This is a rough estimate, because the helium is concentrated in the core and not spread evenly, but the detailed models agree with it: the luminosity has risen by about $30\%$. The reason is mechanical. As four hydrogen nuclei become one helium nucleus, the core has fewer particles to provide pressure. It contracts and heats up, and more radiation flows out. That the early Earth nevertheless had liquid water is known as the *faint young Sun problem*, and is usually answered with a stronger greenhouse effect.

## How the model is tested

Luminosity, radius and surface composition are not tests, since they were put in. Independent evidence comes from two sources.

**Oscillations.** The Sun rings like a bell, and the frequencies reveal the speed of sound inside. *Helioseismology* finds the base of the convection zone at a depth of $0.287\pm0.001\,R$ and a helium fraction of $0.2485\pm0.0034$ in the envelope. Model S gives $0.288$ and $0.245$, although neither number was used to build it.

**Neutrinos.** Reactions in the core send out neutrinos that escape directly. The rare energetic ones from boron-8 depend on roughly the eighteenth power of $T_\text c$, so they act as a thermometer. The Sudbury detector measured their total flux as $(5.25\pm0.20)\times10^{10}\unit{m^{-2}\,s^{-1}}$, against $5.46\times10^{10}$ in a recent model.

The agreement is not perfect. Since 2000 new analyses of the solar spectrum have lowered the abundances of oxygen, carbon and nitrogen. Less oxygen means less opacity, and models with the 2009 values have a convection zone only $0.276\,R$ deep and an envelope helium fraction of $0.235$. Both miss the measurements by about four standard errors or more. Whether the abundances or the opacities are at fault is the subject of the *solar abundance problem*.

## Common misconceptions

- **"The model predicts the Sun's luminosity."** It is an input to the calibration. The predictions are the interior profiles, the neutrino fluxes and the oscillation frequencies.
- **"Standard means final."** Different groups use different opacities, reaction rates and abundances. The central temperatures of the modern models compared in the review still lie within about $2\%$ of each other.
- **"The composition is the same everywhere."** It is kept uniform only in the convection zone, which is stirred. At the centre about half of the hydrogen is gone, and settling leaves slight gradients in between.
- **"The model covers the whole Sun."** It ends in a simple atmosphere just above the visible surface. Sunspots, the corona and the solar cycle need magnetic fields, which it omits.

## Connections

This page applies the [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md) to the star introduced in [the Sun as a star](the-sun-as-a-star.md). The next pages take the model apart from the inside out: *the solar core*, *the radiative zone* and *the convection zone*. *Helioseismology* and *solar neutrinos* explain the two tests. Calibrated on the Sun, the same value of $\alpha$ is often carried over to models of other stars, described under [stellar evolution](../../astrophysics/stars/stellar-evolution.md).
