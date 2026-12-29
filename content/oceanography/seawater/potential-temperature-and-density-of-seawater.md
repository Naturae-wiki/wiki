---
id: oceanography/seawater/potential-temperature-and-density-of-seawater
title: "Potential temperature and potential density of seawater"
summary: "Removing the effect of compression to compare water parcels at different depths, and sigma notation for density."
prerequisites: [oceanography/seawater/equation-of-state-of-seawater]
tags: [oceanography, potential-temperature, potential-density, stratification]
aliases: [temperatura potenziale dell'acqua di mare, densità potenziale, sigma-t]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Potential temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Potential_temperature"
    license: "CC-BY-SA-4.0"
    note: "Definition, surface reference in the ocean, difference from in-situ temperature almost always below 1.5 °C, not an exact measure of heat content."
  - title: "Potential density"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Potential_density"
    license: "CC-BY-SA-4.0"
    note: "Definition, sigma notation, reference pressures in multiples of 100 bar, stability criterion, neutral density."
  - title: "TEOS-10"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/TEOS-10"
    license: "CC-BY-SA-4.0"
    note: "Conservative Temperature as a measure of potential enthalpy and heat content; GSW software."
---

Haul water up from the bottom of an ocean trench in a sealed, insulated bag that can stretch, and it cools on the way, although no heat leaves it. The pressure falls, the water expands a little, and it pays for the work of expansion with its own internal energy. The change is about a degree over ten kilometres. That sounds negligible, but neighbouring deep waters can differ by a tenth of a degree or less. Whoever compares raw readings from different depths compares, in part, the depths.

The remedy is to bring all the samples, in thought, to the same pressure without exchange of heat, and to compare them there. The temperature they would then have is the *potential temperature*, and the density the *potential density*. In the ocean the same idea serves as in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), with a much smaller correction.

## How much does compression warm water?

Consider a parcel of fixed salinity whose pressure changes reversibly and without heat exchange. Its specific entropy $s(T,p)$ stays constant:

$$
0=\dd s=\left(\frac{\partial s}{\partial T}\right)_p\dd T+\left(\frac{\partial s}{\partial p}\right)_T\dd p .
$$

The first derivative is $c_p/T$, by the definition of specific heat at constant pressure. For the second, a [Maxwell relation](../../thermodynamics/thermodynamic-potentials/maxwell-relations.md) gives $(\partial s/\partial p)_T=-(\partial v/\partial T)_p=-\alpha/\rho$, where $v=1/\rho$ and $\alpha$ is the thermal expansion coefficient of the [equation of state](equation-of-state-of-seawater.md). Hence

$$
\Gamma=\left(\frac{\partial T}{\partial p}\right)_s=\frac{\alpha T}{\rho c_p},
$$

the **adiabatic lapse rate**, with $T$ in kelvin. It is positive because seawater expands on heating.

**Numbers.** At $4000\unit{dbar}$ and $2\unit{^\circ C}$, for a salinity of $34.85\unit{g/kg}$, the standard equation gives $\alpha=1.70\times10^{-4}\unit{K^{-1}}$, $\rho=1045.8\unit{kg/m^3}$ and $c_p=3880\unit{J/(kg\,K)}$, so

$$
\Gamma=\frac{1.70\times10^{-4}\times275.15}{1045.8\times3880}=1.15\times10^{-8}\unit{K/Pa},
$$

that is $0.115\unit{K}$ per $1000\unit{dbar}$, or roughly per kilometre. Near the surface the same cold water has only $0.049\unit{K}$ per $1000\unit{dbar}$, because its $\alpha$ is smaller there. Dry air cools by almost $10\unit{K}$ per kilometre of ascent: per metre of height the change is $\Gamma\rho g=g\alpha T/c_p$, and cold water has an $\alpha$ some twenty to seventy times smaller than air, and a $c_p$ four times larger.

## Potential temperature

The **potential temperature** $\theta$ of a parcel is the temperature it would reach if moved adiabatically, at constant salinity, to a reference pressure $p_r$. In the ocean $p_r$ is usually the surface, $p_r=0$. In terms of the lapse rate,

$$
\theta=T-\int_{p_r}^{p}\Gamma\,\dd p' ,
$$

with $\Gamma$ evaluated along the parcel's own path. Equivalently, $\theta$ is defined by $s(S,\theta,p_r)=s(S,T,p)$, which is how it is computed in practice.

**Worked example.** For the water above, $T=2.00\unit{^\circ C}$ at $4000\unit{dbar}$. The lapse rate rises almost linearly from $0.049$ to $0.115\unit{K}$ per $1000\unit{dbar}$, so the integral is about $\tfrac12(0.049+0.115)\times4=0.33\unit{K}$ and $\theta\approx1.67\unit{^\circ C}$. The full calculation gives $1.666\unit{^\circ C}$.

**Check against a published case.** In the [test cast of the TEOS-10 software](https://www.teos-10.org/pubs/gsw/html/gsw_pt0_from_t.html) the level at $1000\unit{dbar}$ has $T=4.404\unit{^\circ C}$ and $\theta=4.325\unit{^\circ C}$, a difference of $0.079\unit{K}$. The formula, with values at the middle of the path ($\alpha=1.17\times10^{-4}\unit{K^{-1}}$, $\rho=1030\unit{kg/m^3}$, $c_p=3975\unit{J/(kg\,K)}$), gives $0.079\unit{K}$.

In a deep trench filled with well-mixed water, $\theta$ is uniform while $T$ *rises* towards the bottom. A profile of $T$ would suggest warm water under cold, ready to overturn. The profile of $\theta$ shows that the water is neutral.

![Left: measured temperature that water of potential temperature 1 degree Celsius and salinity 34.7 grams per kilogram has at each pressure, computed with TEOS-10. Right: difference in density between the two waters A and B of the text when both are brought to the same reference pressure; the points mark three common choices](../../../figures/oceanography/seawater/adiabatic-column-and-reference-pressure.svg)

## Potential density and sigma notation

Seawater densities all begin with $10$, so the first digits are dropped. The quantity $\rho-1000\unit{kg/m^3}$ is called $\sigma$. The **potential density** of a parcel is the density it would have at the reference pressure:

$$
\rho_\theta=\rho(S,\theta,p_r),\qquad \sigma_\theta=\rho_\theta-1000\unit{kg/m^3},
$$

with $\theta$ referred to the same $p_r$. For $p_r=0$ one writes $\sigma_\theta$ or $\sigma_0$; for $2000$ and $4000\unit{dbar}$, $\sigma_2$ and $\sigma_4$. The older $\sigma_t$ uses the measured temperature at zero pressure, which removes the direct effect of pressure but not the adiabatic change of temperature.

For the sample above, the density in place is $1045.78\unit{kg/m^3}$, while $\sigma_0=27.75\unit{kg/m^3}$. Of the $18\unit{kg/m^3}$ between them, none says anything about where the water would float.

## Stability

Does a parcel moved from depth to a neighbouring level come back? It arrives with its own $\theta$ and $S$, and takes the local pressure. If the potential density, with a reference pressure near the local one, decreases upward, the parcel lifted is heavier than its new neighbours and sinks back. In terms of the measured density, the [squared buoyancy frequency](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md) for a compressible fluid is

$$
N^2=-\frac g\rho\frac{\dd\rho}{\dd z}-\frac{g^2}{c^2},
$$

with $z$ upward and $c$ the speed of sound. The second term removes the compression.

**Worked example.** In the same test cast the density in place is $1029.84\unit{kg/m^3}$ at $600\unit{dbar}$ and $1032.00$ at $1000\unit{dbar}$, $396\unit{m}$ lower. The first term is $9.81\times2.165/(1030.9\times396.3)=5.20\times10^{-5}\unit{s^{-2}}$. With $c=1486\unit{m/s}$ the second is $4.36\times10^{-5}\unit{s^{-2}}$. The difference is $N^2=8.4\times10^{-6}\unit{s^{-2}}$. More than four fifths of the density increase is compression and gives no stability at all. The direct calculation from temperature and salinity, on the [pycnocline page](thermocline-and-pycnocline.md), gives $8.5\times10^{-6}\unit{s^{-2}}$.

## The choice of reference pressure

Cold water is more compressible than warm. Two waters may therefore have the same density at the surface and not at depth. Take water A at $\theta=-0.5\unit{^\circ C}$ with $34.85\unit{g/kg}$, and B at $2.2\unit{^\circ C}$ with $35.07\unit{g/kg}$, values that resemble cold bottom water and North Atlantic deep water:

| | A | B | A − B |
|---|---|---|---|
| $\sigma_0$ | 27.879 | 27.880 | −0.001 |
| $\sigma_4$ | 46.155 | 45.849 | +0.306 |

At the surface they are equal within the uncertainty of the salinity. At $4000\unit{dbar}$ A is clearly denser and lies below B. In the deep Atlantic $\sigma_0$ can even *decrease* downward in water that is stable. The rule is to choose $p_r$ near the depth of interest. To follow one surface across a whole ocean, a *neutral density* is constructed, whose surfaces are, very nearly, the ones along which a parcel moves without a buoyancy force.

## Common mistakes and where it leads

- **Equating potential temperature and heat content.** The specific heat depends on salinity and temperature, so $\theta$ is not exactly conserved in mixing. TEOS-10 introduces the *Conservative Temperature*, proportional to potential enthalpy, which is much closer to a measure of heat.
- **Quoting $\sigma$ without a reference pressure.**
- **Subtracting values of $\sigma_0$ and $\sigma_4$.** They belong to different pressures.
- **Expecting $\theta$ to stay constant near the surface.** Sunlight, evaporation and mixing change it. It is conserved only while the parcel exchanges neither heat nor salt.

Because they change only by mixing in the interior, $\theta$ and salinity serve as labels of [water masses](../circulation/water-masses-and-ts-diagrams.md). The profiles come from [hydrographic surveys](../observing-and-climate/ctd-and-hydrographic-surveys.md).
