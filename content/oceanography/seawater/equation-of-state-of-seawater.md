---
id: oceanography/seawater/equation-of-state-of-seawater
title: "Equation of state of seawater"
summary: "Density as a function of temperature, salinity and pressure, its nonlinearity, cabbeling, thermobaricity and TEOS-10."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity, thermodynamics/temperature-and-heat/equations-of-state]
tags: [oceanography, seawater, density, cabbeling, teos-10]
aliases: [equazione di stato dell'acqua di mare, densità dell'acqua di mare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "TEOS-10"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/TEOS-10"
    license: "CC-BY-SA-4.0"
    note: "Gibbs potential as basis, adoption in 2009 (IOC) and 2011 (IUGG), differences from EOS-80, salinity anomaly, open GSW software."
  - title: "Seawater"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seawater"
    license: "CC-BY-SA-4.0"
    note: "Surface density 1020-1029 kg/m³, 1023.6 kg/m³ at 25 °C and 35 g/kg, 1050 kg/m³ or more at great depth."
  - title: "Cabbeling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cabbeling"
    license: "CC-BY-SA-4.0"
    note: "Mixture denser than both parents, origin in the nonlinear equation of state, Weddell and Greenland Seas."
  - title: "Ocean stratification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_stratification"
    license: "CC-BY-SA-4.0"
    note: "Form of the UNESCO equation with density at zero pressure and a bulk modulus K(S,T,p)."
---

A litre of seawater has a mass of about $1.025\unit{kg}$. Warm it and it becomes lighter; add salt or squeeze it and it becomes heavier. All these changes are small: at the surface of the ocean the density stays between about $1020$ and $1029\unit{kg/m^3}$, and even at the bottom of a deep basin it is only a few percent greater. Yet gravity acts on the differences all the time, and they decide which water sinks, which floats, and how strongly currents are driven. Resolving them takes a density known far better than to one part in a thousand, and so a careful **equation of state**: a function

$$
\rho=\rho(S,T,p)
$$

of salinity, temperature and pressure. Here $S$ is the absolute [salinity](seawater-composition-and-salinity.md) in $\mathrm{g/kg}$ and $p$ the *sea pressure*, zero at the surface. It is usually given in decibars: $1\unit{dbar}=10^4\unit{Pa}$, about the pressure of one metre of water.

## Three coefficients

As for any [equation of state](../../thermodynamics/temperature-and-heat/equations-of-state.md), small changes are described by partial derivatives. Dividing the differential of $\rho$ by $\rho$ gives

$$
\frac{\dd\rho}{\rho}=-\alpha\,\dd T+\beta\,\dd S+\kappa\,\dd p,
$$

$$
\alpha=-\frac1\rho\left(\frac{\partial\rho}{\partial T}\right)_{S,p},\qquad
\beta=\frac1\rho\left(\frac{\partial\rho}{\partial S}\right)_{T,p},\qquad
\kappa=\frac1\rho\left(\frac{\partial\rho}{\partial p}\right)_{S,T}.
$$

They are the thermal expansion coefficient, the haline contraction coefficient and the compressibility. The table was computed with the open software of the international standard, described below, for $S=35.17\unit{g/kg}$ (practical salinity $35$).

| $T$ (°C) | $p$ (dbar) | $\rho$ ($\mathrm{kg/m^3}$) | $\alpha$ ($10^{-4}\,\mathrm{K^{-1}}$) | $\beta$ ($10^{-4}\,\mathrm{kg/g}$) |
|---|---|---|---|---|
| 0 | 0 | 1028.1 | 0.53 | 7.8 |
| 10 | 0 | 1027.0 | 1.66 | 7.6 |
| 20 | 0 | 1024.8 | 2.58 | 7.4 |
| 0 | 4000 | 1046.4 | 1.54 | 7.4 |
| 10 | 4000 | 1044.3 | 2.32 | 7.2 |
| 20 | 4000 | 1041.6 | 2.98 | 7.1 |

The compressibility is close to $4.6\times10^{-10}\unit{Pa^{-1}}$ in cold surface water, and falls by about a tenth at $4000\unit{dbar}$.

The salt coefficient is almost constant. The thermal one is not: at the surface it is five times larger at $20\unit{^\circ C}$ than at $0\unit{^\circ C}$. One kelvin of cooling counts as much as $0.35\unit{g/kg}$ of salt in warm water, but only $0.07\unit{g/kg}$ near freezing. In polar seas salt decides the density.

**No density maximum.** Pure water is densest near $4\unit{^\circ C}$, where $\alpha$ changes sign. Salt lowers the temperature of this maximum faster than it lowers the freezing point, and the standard equation gives equality at about $24\unit{g/kg}$. Saltier water, which includes nearly all the open ocean, becomes denser all the way to freezing. A cooled sea surface therefore keeps sinking, while a cooled lake stops overturning at $4\unit{^\circ C}$.

## Compression by the water above

Worked example: how much does the ocean shrink under its own weight? Take a column of depth $H$ with surface density $\rho_0$, at rest, with constant $\kappa$. At depth $d$ the pressure is nearly $\rho_0gd$, so a layer is thinner by the fraction $\kappa\rho_0gd$. Summing over the column,

$$
\Delta H=\int_0^H\kappa\rho_0g\,d\;\dd d=\tfrac12\kappa\rho_0gH^2 .
$$

With $\kappa=4.5\times10^{-10}\unit{Pa^{-1}}$, $\rho_0=1027\unit{kg/m^3}$ and the mean ocean depth $H=3688\unit{m}$, $\Delta H=31\unit{m}$. If water were incompressible, the sea level over such a column would stand about thirty metres higher.

**Check.** At $4000\unit{dbar}=4\times10^7\unit{Pa}$ and $2\unit{^\circ C}$, with a mean $\kappa$ of $4.35\times10^{-10}\unit{Pa^{-1}}$, the density should grow by the factor $e^{0.0174}$, from $1028.0$ to $1046.0\unit{kg/m^3}$. The full equation also gives $1046.0$.

## Cabbeling: a mixture heavier than its parts

Let two waters have the same density and pressure but different temperatures and salinities, $\Delta T=T_2-T_1$. Mix them in proportions $x$ and $1-x$. If heat and salt are conserved and the specific heat is taken as constant, $T$ and $S$ of the mixture vary linearly with $x$. Neglect the variation of $\beta$, and let $\alpha$ grow linearly with temperature at the rate $\alpha_T=\partial\alpha/\partial T$. Differentiating the density twice along the mixing line leaves only the curved term (squares of the small quantities $\alpha\Delta T$, $\beta\Delta S$ are dropped):

$$
\frac{\dd^2\rho}{\dd x^2}=-\rho\,\alpha_T(\Delta T)^2 .
$$

The excess over the parents vanishes at $x=0$ and $x=1$, so integrating twice gives

$$
\Delta\rho=\tfrac12\rho\,\alpha_T(\Delta T)^2\,x(1-x),\qquad \Delta\rho_\text{max}=\tfrac18\rho\,\alpha_T(\Delta T)^2 .
$$

It is positive whatever the sign of $\Delta T$, as long as $\alpha_T>0$. The mixture is denser than both parents. This is **cabbeling**.

**Worked example.** Water at $0\unit{^\circ C}$ and $33.97\unit{g/kg}$ has the same surface density, $1027.15\unit{kg/m^3}$, as water at $8\unit{^\circ C}$ and $35.00\unit{g/kg}$. Between them $\alpha$ goes from $0.49$ to $1.46\times10^{-4}\unit{K^{-1}}$, so $\alpha_T=1.2\times10^{-5}\unit{K^{-2}}$ and

$$
\Delta\rho_\text{max}=\tfrac18\times1027\times1.2\times10^{-5}\times64\unit{kg/m^3}\approx0.10\unit{kg/m^3}.
$$

The full equation gives $0.102$. That is enough to make the mixture sink through weakly layered water. The effect has been noted in the Weddell and Greenland Seas, where cold fresh water meets warmer salty water.

![Left: thermal expansion coefficient of seawater of practical salinity 35 against temperature at three pressures. Right: density excess of mixtures of the two waters of the example, from the full equation of state (points) and from the quadratic estimate (curve)](../../../figures/oceanography/seawater/thermal-expansion-and-cabbeling.svg)

## Thermobaricity: cold water is easier to squeeze

At $0\unit{^\circ C}$ the coefficient $\alpha$ triples between the surface and $4000\unit{dbar}$. Because mixed second derivatives of $\ln\rho$ are equal,

$$
\left(\frac{\partial\alpha}{\partial p}\right)_T=-\left(\frac{\partial\kappa}{\partial T}\right)_p ,
$$

this is the same as saying that $\kappa$ decreases with temperature: cold water is more compressible than warm. The effect is called **thermobaricity**. Move the two waters of the last example, equal in density at the surface, down to $2000\unit{dbar}$. The cold one is now denser by $0.43\unit{kg/m^3}$. So a statement such as "this water is denser than that" may depend on the pressure at which they are compared, and the [potential density](potential-temperature-and-density-of-seawater.md) needs a stated reference pressure. A cold plume that begins to sink gains an extra push as it descends.

## TEOS-10

No simple theory gives $\rho(S,T,p)$ to the accuracy required. The function is fitted to laboratory measurements. The older standard, EOS-80, wrote it as $\rho(S,T,p)=\rho(S,T,0)/(1-p/K)$, with polynomials for the surface density and for the bulk modulus $K(S,T,p)$. Heat capacity and the speed of sound had separate formulas, not fully consistent with one another.

Its successor, **TEOS-10**, was adopted by the Intergovernmental Oceanographic Commission in 2009. It starts from a single function, the specific [Gibbs energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) $g(S,T,p)$. Everything else follows by differentiation, for example

$$
\frac1\rho=\left(\frac{\partial g}{\partial p}\right)_{S,T},
$$

so the results agree with one another by construction. It uses absolute salinity in place of the [practical scale](measuring-salinity.md), with a correction that depends on the region because the composition of sea salt varies slightly.

## Common mistakes and where it leads

- **Using one value of $\alpha$ everywhere.** Between polar and tropical surface water it varies more than fivefold.
- **Mixing salinity scales.** Practical $35$ is $35.17\unit{g/kg}$; the difference changes the density by about $0.13\unit{kg/m^3}$.
- **Taking all of the increase with depth as stability.** Most of it is compression.
- **Confusing gauge and absolute pressure.** Sea pressure excludes the atmosphere, about $10\unit{dbar}$.

The equation of state also fixes the speed of [sound in the ocean](sound-in-the-ocean.md), and it underlies the [temperature-salinity diagram](../circulation/water-masses-and-ts-diagrams.md).
