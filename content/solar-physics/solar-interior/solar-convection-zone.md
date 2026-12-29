---
id: solar-physics/solar-interior/solar-convection-zone
title: The convection zone and mixing-length theory
summary: Why the outer third of the Sun convects, the Schwarzschild criterion and the mixing-length description of convective energy transport.
prerequisites: [solar-physics/solar-interior/radiative-zone-and-photon-diffusion]
tags: [solar-physics, convection, mixing-length, opacity, energy-transport]
aliases: [zona convettiva, criterio di Schwarzschild, teoria della lunghezza di mescolamento]
references:
  - title: Dynamics of Large-Scale Solar Flows
    author: H. Hotta, Y. Bekki, L. Gizon, Q. Noraz and M. Rast
    url: https://doi.org/10.1007/s11214-023-01021-6
    license: CC-BY-4.0
    note: Checked the mixing-length relations, depth and density contrast, superadiabaticity at base and surface, inertial-mode limit and the convective conundrum.
  - title: "Astronomy 2e, The Solar Interior: Observations"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59888/index.cnxml
    license: CC-BY-4.0
    note: Checked that helioseismology puts the base of the convection zone about 30 percent of the way from the surface to the centre.
  - title: Astronomy 2e, The Structure and Composition of the Sun
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the density of the photosphere, about one ten-thousandth of that of air at sea level, and the granules.
  - title: Convection zone
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Convection_zone
    license: CC-BY-SA-4.0
    note: Checked the roles of heavy-element opacity and partial ionisation, and which stars have convective cores or envelopes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About 30 percent of the way down from the Sun's surface, the way energy travels changes completely. Below that depth it leaks outwards as light, scattered and absorbed at every step. Above it the gas has become so opaque that light would need an enormous temperature drop to get through, and the gas finds a cheaper solution: hot parcels rise, give up their heat and sink again. The Sun's **convection zone** is this boiling outer shell, about 200,000 km deep. It fills roughly two thirds of the Sun's volume, although it holds only a small part of its mass. This page asks when a layer of gas starts to boil, why the Sun does so in its outer part, and how fast the gas must move to carry the sunlight.

## When a layer becomes unstable

Imagine lifting a small blob of gas by a distance $\Delta r$. Sound crosses it quickly, so its pressure always equals that of the gas around it. Heat leaks in or out slowly, so its temperature follows the adiabatic law. Describe both temperature profiles by their logarithmic slopes with respect to pressure:

$$
\nabla = \frac{\dd\ln T}{\dd\ln P}\ \text{(surroundings)},\qquad
\nabla_\text{ad} = \left(\frac{\dd\ln T}{\dd\ln P}\right)_\text{ad}\ \text{(blob)} .
$$

Let $H_P = -\dd r/\dd\ln P$ be the **pressure scale height**, the distance over which the pressure falls by a factor $e$. Over the height $\Delta r$, $\ln P$ falls by $\Delta r/H_P$. The surroundings cool by $T\nabla\,\Delta r/H_P$ and the blob by $T\nabla_\text{ad}\,\Delta r/H_P$, so the blob ends up with the temperature excess

$$
\Delta T = T\,(\nabla-\nabla_\text{ad})\,\frac{\Delta r}{H_P} .
$$

In a gas of uniform composition, hotter at equal pressure means lighter. If $\nabla>\nabla_\text{ad}$ the blob is buoyant and keeps rising. If $\nabla<\nabla_\text{ad}$ it is heavier than its surroundings and sinks back. A layer in which radiation carries all the energy has $\nabla=\nabla_\text{rad}$, the gradient found on the [radiative zone](radiative-zone-and-photon-diffusion.md) page:

$$
\nabla_\text{rad} = \frac{3\,\kappa P L}{64\pi\sigma G m T^4},
$$

with opacity $\kappa$, luminosity $L$, enclosed mass $m$ and Stefan–Boltzmann constant $\sigma$. The **Schwarzschild criterion** says that such a layer is stable only if $\nabla_\text{rad}<\nabla_\text{ad}$. For a fully ionised monatomic gas $\nabla_\text{ad} = 0.4$.

## Why the outer part of the Sun convects

Hydrostatic equilibrium does not care how energy is carried, and $L$ and $m$ are almost constant in the outer third of the Sun. What decides is the combination $\kappa P/T^4$.

In the cooler gas outside the core, heavy elements such as oxygen and iron keep some of their electrons, and these absorb light well. A rough law for this kind of absorption (Kramers' law) is $\kappa\propto\rho\,T^{-3.5}$. Now follow an adiabat outwards. There $P\propto T^{5/2}$ and $\rho\propto T^{3/2}$, so

$$
\nabla_\text{rad}\propto\frac{\rho\,T^{-3.5}\,P}{T^{4}}\propto T^{\,1.5-3.5+2.5-4} = T^{-3.5} .
$$

Every halving of the temperature multiplies the gradient that radiation would need by 11. Once $\nabla_\text{rad}$ has passed $0.4$ it soars, as the left panel shows, and radiation has no hope of coping until the gas becomes transparent.

![Left: the gradient that radiation would need, computed with a Kramers opacity fixed to reach 0.4 at 0.71 solar radii. It lies below the adiabatic value in the interior and rises a thousandfold in the shaded convection zone. Right: speed and excess gradient from mixing-length theory along the same adiabat, on a logarithmic scale.](../../../figures/solar-physics/solar-interior/convection-zone-gradients.svg)

Nearer the surface a second effect helps. Where hydrogen and helium are only partly ionised, compressing the gas spends energy on ionisation and not on heating. The temperature of a moving blob then changes less, $\nabla_\text{ad}$ drops well below $0.4$, and instability comes even more easily.

## Mixing-length theory

Knowing that a layer convects does not tell us how much heat it carries. Turbulent convection has no exact solution, so stellar models use a recipe. Blobs are assumed to travel a **mixing length** $\ell = \alpha H_P$ and then dissolve, with $\alpha$ a number of order one. Write $\delta = \nabla-\nabla_\text{ad}$ for the **superadiabaticity**, the excess over the adiabatic gradient.

A blob met at a random moment has covered about $\ell/2$, so its excess temperature is $\Delta T = T\delta\,\ell/2H_P$, and its density deficit is $\Delta\rho/\rho = \Delta T/T$ in size. The buoyant acceleration at that point is $g\,\Delta T/T$. It grew steadily from zero, so its average along the path is half as much, and the work per unit mass is $\frac12 g\frac{\Delta T}{T}\frac\ell2$. The usual assumption is that half of this becomes the blob's kinetic energy, while the rest pushes other gas aside:

$$
\tfrac12v^2 = \tfrac18\,g\,\ell\,\frac{\Delta T}{T}
\quad\Rightarrow\quad
v^2 = \frac{g\,\delta\,\ell^2}{8H_P} = \frac{\alpha^2}{8}\,\frac{P}{\rho}\,\delta .
$$

The last step uses $gH_P = P/\rho$, which follows from hydrostatic equilibrium. The blobs carry heat $c_P\Delta T$ per unit mass, so the convective flux, with $c_P$ the specific heat at constant pressure, is

$$
F = \rho\,c_P\,\Delta T\,v = \frac{\alpha^2}{4\sqrt2}\,\rho\,c_PT\,\sqrt{\frac P\rho}\;\delta^{3/2} .
$$

The units are right: $\rho c_PT$ is an energy per volume and $\sqrt{P/\rho}$ a speed, close to the speed of sound. In words, the flux is the heat content of the gas moving at the speed of sound, reduced by $\delta^{3/2}$. The numerical factors depend on the version of the theory. The scalings $v^2\propto\delta$ and $F\sim\rho v^3$ do not.

## Worked example: the base of the zone

**Temperature.** Along an adiabat $\dd T/\dd r = \nabla_\text{ad}\,(T/P)\,\dd P/\dd r$. Insert $\dd P/\dd r = -GM\rho/r^2$ and $P/\rho = k_\text BT/\mu m_\text u$, with $\mu\approx0.6$ the mean particle mass in atomic mass units for ionised solar gas. The temperature cancels on the right, and integrating from the surface, where $T$ is negligible, gives

$$
T(r) = 0.4\,\frac{\mu m_\text uGM}{k_\text BR}\left(\frac Rr-1\right) = 5.5\times10^6\unit K\left(\frac Rr-1\right).
$$

At $r = 0.71R$ this is $2.2\times10^6\unit K$, the same value, to two digits, as in the solar model quoted on the [radiative zone](radiative-zone-and-photon-diffusion.md) page. Apart from the measured depth of the zone, no opacity, no convection theory and no surface physics were needed.

**Speed.** The flux there is $F = L/4\pi r^2 = 3.83\times10^{26}/(4\pi\times(4.94\times10^8)^2) = 1.25\times10^8\unit{W/m^2}$. The density follows from the photosphere, whose density is about $10^{-4}$ that of air, and from the contrast of about one million across the zone: something above $100\unit{kg/m^3}$. Take $\rho = 200\unit{kg/m^3}$, close to the $190$ of the solar model, and $\alpha = 1$. Then $P/\rho = 3.1\times10^{10}\unit{m^2/s^2}$, $c_PT = \frac52P/\rho = 7.8\times10^{10}\unit{J/kg}$, and

$$
\delta = \left(\frac{4\sqrt2\times1.25\times10^8}{200\times7.8\times10^{10}\times1.77\times10^5}\right)^{2/3}\approx4\times10^{-7},
\qquad v\approx40\unit{m/s}.
$$

Blobs less than a degree hotter than their surroundings carry the whole power of the Sun, at one six-thousandth of the speed of sound. With $H_P = P/\rho g = 5.7\times10^7\unit m$, one scale height takes about 17 days, comparable with the Sun's rotation period. That coincidence is what lets rotation shape the flow.

**Check at the top.** Put photospheric values in the same formula: $\rho\approx1.2\times10^{-4}\unit{kg/m^3}$, $T\approx5800\unit K$ and $F = 6.3\times10^7\unit{W/m^2}$. The result is $\delta\approx3$, no longer small. Convection in such thin gas is hopelessly inefficient, the gradient becomes strongly superadiabatic, and radiation takes over as the gas turns transparent.

## What fixes the mixing length

Because $\delta$ is so tiny, nearly all of the zone follows a single adiabat, whatever $\alpha$ is. The parameter matters in the thin layer near the top, where $\delta$ is large. The temperature jump there decides *which* adiabat the interior follows, and so the radius of the model. Solar models use this in reverse: $\alpha$ is adjusted until the radius at the Sun's present age is right. The calibrated value is then applied to other stars, which is a convenient assumption, not a law.

Observation supplies two tests. Sound waves feel a kink in the temperature gradient at the base, and [helioseismology](helioseismology.md) places it about 30 percent of the way in. At the top, the pattern of *granulation* shows the convection directly. In between the recipe looks less secure. Large-scale flows inferred from solar oscillations are mostly weaker than simulations predict, and waves shaped by the Sun's rotation suggest an average $\delta$ below $2\times10^{-7}$, about ten times smaller than standard mixing-length models give. This unsolved mismatch is called the **convective conundrum**.

## Common misconceptions

- **"It convects because it is hot below."** Stars are hotter inside whether they convect or not. What counts is whether the gradient exceeds the adiabatic one.
- **"Convection means a steep temperature gradient."** The opposite holds for most of the zone: convection *lowers* the gradient from the huge $\nabla_\text{rad}$ to almost exactly $0.4$.
- **"Blobs travel from bottom to top."** Density falls by a factor of a million, so most rising gas must turn over within about a scale height. Very little of the gas at the base reaches the surface in one go.
- **"Every star has a convective envelope like the Sun's."** On the main sequence, stars above about 1.3 solar masses have convective *cores*, and red dwarfs below 0.35 solar masses convect throughout.

## Connections

The criterion is the one that governs rising air in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), and the [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md) show where it enters a stellar model. The position of the base depends on the opacity of heavy elements, which makes it a sensitive test of the *solar chemical abundances*. Convection in a rotating Sun drives *differential rotation*, and the two together feed the *solar dynamo*.
