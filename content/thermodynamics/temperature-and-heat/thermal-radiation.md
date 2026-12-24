---
id: thermodynamics/temperature-and-heat/thermal-radiation
title: "Thermal radiation"
summary: "Emission and absorption of radiation by bodies, the Stefan-Boltzmann law and emissivity."
prerequisites: [thermodynamics/temperature-and-heat/heat-transfer]
tags: [thermodynamics, heat-transfer, radiation]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": radiation and the Stefan–Boltzmann law."
  - title: "Stefan–Boltzmann law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law"
    license: "CC-BY-SA-4.0"
    note: "Dates of Stefan's and Boltzmann's work, value of the constant, emissivity and Kirchhoff's law."
aliases: [irraggiamento termico, radiazione termica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sit by a campfire and your face is warm while your back is cold. The hot air of the fire goes straight up, so it is not the air that warms you: the energy crosses the gap as electromagnetic waves. Every body emits such waves, because its charges are in constant thermal motion and accelerated charges radiate. This is **thermal radiation**. You are emitting it now, in the infrared, at several hundred watts, and you do not notice because the walls around you send almost as much back. That is the picture to keep in mind: everything glows all the time, more strongly the hotter it is, and heat transfer by radiation is the *difference* between what a body sends out and what it takes in.

## Stefan–Boltzmann law

A **black body** absorbs all the radiation that falls on it, at every wavelength. The power it emits per unit area of surface depends only on its absolute temperature $T$:

$$
\frac{P}{A} = \sigma T^4, \qquad \sigma = 5.670\times10^{-8}\unit{W/(m^2\,K^4)}.
$$

Here $P$ is in watts, $A$ in square metres, and $\sigma$ is the **Stefan–Boltzmann constant**. Josef Stefan inferred the fourth power from measurements in the 1870s, and Ludwig Boltzmann derived it from thermodynamics in 1884. The dependence is steep: doubling the temperature multiplies the emission by $16$. At $300\unit{K}$ a black surface emits $459\unit{W/m^2}$; at $5772\unit{K}$, the temperature of the Sun's surface, $6.29\times10^7\unit{W/m^2}$.

A real surface emits less by a factor $e$, the **emissivity**, a pure number between $0$ and $1$:

$$
P = e\sigma AT^4 .
$$

Skin, paper, water and most paints have $e \approx 0.9$ or more in the infrared, whatever their colour to the eye. Polished metals have $e$ of a few hundredths.

## Good absorbers are good emitters

Emission and absorption are linked. Put a small body inside a closed oven and wait until both are at the same temperature $T$. The radiation in the oven falls on the body with the same intensity as black-body radiation at $T$, that is $\sigma T^4$ per unit area. The body absorbs a fraction $a$ of it, its **absorptivity**, and emits $e\sigma T^4$. If $a$ and $e$ were different, the body would warm up or cool down spontaneously, starting from equal temperatures, against the [second law](../second-law/clausius-statement.md). So

$$
e = a .
$$

This is **Kirchhoff's law**. Imagining a filter that passes only one wavelength extends the argument: the equality holds separately at each wavelength (and direction). It does *not* say that absorption of sunlight equals emission in the infrared, since those are different wavelengths. White paint absorbs little visible light and yet emits infrared almost like a black body, which keeps white roofs cool.

## Net exchange

Let a body at $T$ be entirely surrounded by walls at $T_\text{env}$, much larger than itself. It emits $e\sigma AT^4$ and absorbs $e\sigma AT_\text{env}^4$, if its absorptivity for the radiation of the walls equals its own $e$. That is a good approximation when the two temperatures are not very different. The net loss is

$$
P_\text{net} = e\sigma A\left(T^4 - T_\text{env}^4\right).
$$

**Limiting cases.** At $T = T_\text{env}$ the net flow is zero, although emission goes on. For $T \gg T_\text{env}$ the surroundings hardly matter. For a small difference $\Delta T$ around a mean temperature $T_m$, $T^4 - T_\text{env}^4 \approx 4T_m^3\,\Delta T$, so radiation behaves like [convection](convection.md) with a coefficient $h_\text{rad} = 4e\sigma T_m^3$.

**Worked example.** A person has skin at $33^\circ\mathrm{C}$, that is $306\unit{K}$, with $e = 0.97$ and an exposed area of $1.5\unit{m^2}$, in a room with walls at $20^\circ\mathrm{C}$, or $293\unit{K}$.

- Emitted: $0.97\times5.67\times10^{-8}\times1.5\times306^4 = 723\unit{W}$.
- Absorbed from the walls: the same with $293^4$, $608\unit{W}$.
- Net loss: $115\unit{W}$, about the power of a body at rest.

The linear formula, with $T_m = 299.5\unit{K}$, gives $h_\text{rad} = 5.9\unit{W/(m^2\,K)}$ and $5.9\times1.5\times13 = 115\unit{W}$ as well. Clothing lowers the loss by lowering the temperature of the outer surface. The example also explains why one feels cold near a large window in winter even when the air is warm: a cold wall sends back less.

## Spectrum and Wien's law

The radiation is spread over a continuous range of wavelengths $\lambda$. For a black body, the power emitted per unit area and per unit wavelength is given by **Planck's law**,

$$
M_\lambda = \frac{2\pi hc^2}{\lambda^5}\,\frac{1}{e^{hc/(\lambda k_BT)} - 1},
$$

with $h$ Planck's constant, $c$ the speed of light and $k_B$ Boltzmann's constant. Both laws of this page follow from it once we use the dimensionless variable $x = hc/(\lambda k_BT)$.

**The peak.** In terms of $x$, $M_\lambda \propto T^5\,x^5/(e^x - 1)$. Setting the derivative with respect to $x$ to zero gives $5\,(1 - e^{-x}) = x$, whose solution other than zero is $x = 4.965$. The peak is therefore always at the same $x$, so

$$
\lambda_\text{max} = \frac{b}{T}, \qquad b = \frac{hc}{4.965\,k_B} = 2.898\times10^{-3}\unit{m\,K}.
$$

This is **Wien's displacement law**. The Sun peaks at $502\unit{nm}$, in the visible; skin at $306\unit{K}$ peaks at $9.5\unit{\mu m}$, where thermal cameras work.

**The total.** Substitute $\lambda = hc/(xk_BT)$ and $|\dd\lambda| = hc\,\dd x/(k_BT\,x^2)$ in $\int M_\lambda\,\dd\lambda$:

$$
\frac PA = \frac{2\pi k_B^4T^4}{h^3c^2}\int_0^\infty\frac{x^3}{e^x - 1}\,\dd x .
$$

Expanding $1/(e^x - 1) = \sum_{n\ge1}e^{-nx}$ and integrating term by term, the integral is $\sum_n6/n^4 = 6\cdot\pi^4/90 = \pi^4/15$. All the temperature dependence is in the factor $T^4$, and

$$
\sigma = \frac{2\pi^5k_B^4}{15\,h^3c^2} = 5.670\times10^{-8}\unit{W/(m^2\,K^4)}.
$$

![Black-body spectra at several temperatures: the total area grows as $T^4$ and the peak shifts to shorter wavelengths as $T$ increases. The shaded band is visible light.](../../../figures/thermodynamics/temperature-and-heat/blackbody-spectra.svg)

The figure shows both effects. It also shows why incandescent bulbs waste energy: at $2700\unit{K}$ only $7\%$ of the emission lies between $380$ and $750\unit{nm}$, against $44\%$ for the Sun.

## A check on the Sun and the Earth

The Sun has radius $6.957\times10^8\unit{m}$ and is $1.496\times10^{11}\unit{m}$ away. Its emission spreads over a sphere, so at the Earth the flux is $6.29\times10^7\times(6.957\times10^8/1.496\times10^{11})^2 = 1361\unit{W/m^2}$, the measured solar constant. (The solar temperature quoted above is defined to make this work; the check is that the same temperature also puts the peak where it is seen.)

The Earth absorbs about $70\%$ of this on its cross-section $\pi R^2$ and emits from its whole surface $4\pi R^2$. Balancing the two, $0.7\times1361/4 = \sigma T^4$ gives $T = 255\unit{K}$. The surface is warmer, about $288\unit{K}$, because the atmosphere absorbs much of the infrared leaving the ground and sends part of it back: the greenhouse effect, treated in [the Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).

## Common mistakes and limits

- **Using Celsius.** The fourth power needs kelvin. In the example, $33^4 - 20^4$ would be meaningless.
- **"Cold bodies do not radiate."** All bodies above absolute zero do. Cold bodies only receive more than they emit when their surroundings are warmer.
- **"Black" as a colour.** Snow looks white but is nearly black in the infrared, and the Sun is close to a black body.
- **"Garden greenhouses work by the greenhouse effect."** They stay warm mainly because the glass stops warm air from escaping by convection.
- **Limits.** The laws assume a surface with a well-defined temperature and sizes and distances much larger than $\lambda_\text{max}$. Lasers, LEDs and fluorescent lamps emit light that is not thermal.

## Connections

This page completes the three mechanisms of [heat transfer](heat-transfer.md). Low-emissivity coatings and the silvered walls of a vacuum flask are its direct applications. Deriving Planck's law itself requires energy to be exchanged in quanta $hf$, with $f$ the frequency, an idea of 1900 that opened quantum physics; the emission of single quanta appears in [stimulated emission](../../optics/lasers/stimulated-emission.md). Radiation crossing a gas that absorbs and emits along the way is the subject of [radiative transfer](../../astrophysics/radiative-processes/radiative-transfer.md).
