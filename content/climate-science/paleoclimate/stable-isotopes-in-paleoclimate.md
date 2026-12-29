---
id: climate-science/paleoclimate/stable-isotopes-in-paleoclimate
title: "Stable isotopes in paleoclimate"
summary: "Oxygen and hydrogen isotope fractionation, delta notation, and isotopes as recorders of temperature and ice volume."
prerequisites: [climate-science/paleoclimate/paleoclimate-proxies, general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes]
tags: [paleoclimate, isotopes, fractionation, water-cycle]
aliases: [isotopi stabili in paleoclimatologia, frazionamento isotopico, distillazione di Rayleigh]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hydrogen isotope biogeochemistry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogen_isotope_biogeochemistry"
    license: "CC-BY-SA-4.0"
    note: "Temperature formulas for the liquid-vapour fractionation of 18O and 2H used for the table, kinetic effect in evaporation, Rayleigh model, origin of slope and intercept of the water line."
  - title: "Equilibrium fractionation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equilibrium_fractionation"
    license: "CC-BY-SA-4.0"
    note: "Definition of the fractionation factor, zero-point energy as its cause, value 1.0098 for 18O at 20 degrees."
  - title: "Rayleigh fractionation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh_fractionation"
    license: "CC-BY-SA-4.0"
    note: "Rayleigh equation, its assumptions and symbols."
  - title: "Proxy (climate)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Proxy_(climate)"
    license: "CC-BY-SA-4.0"
    note: "Isotope ratios of VSMOW; slopes 0.67 (Greenland), 0.76 (East Antarctica) and 0.33 per mil per degree from borehole temperatures."
  - title: "Δ18O"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/%CE%9418O"
    license: "CC-BY-SA-4.0"
    note: "Definition of delta, depletion towards the poles, about 0.22 per mil per degree in carbonate shells, values near -30 per mil in ice cores."
  - title: "Ice core"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice_core"
    license: "CC-BY-SA-4.0"
    note: "Deuterium excess and what it reflects in the moisture source region."
---

Not all water molecules weigh the same. About one oxygen atom in 500 is oxygen-18 instead of oxygen-16, and about one hydrogen atom in 6400 is deuterium. The heavy molecules behave almost exactly like the light ones, but they evaporate slightly less readily and condense slightly more readily. Each time water changes phase, the mixture is sorted a little. Air travelling from the warm ocean to a polar ice sheet loses its water in many small steps, and the sorting adds up to several per cent. The snow that falls at the end therefore carries a record of how much the air had cooled on the way. The nuclei are stable, so the record does not fade by decay.

## Delta notation

The differences are small, so ratios are compared with a standard. With $R={}^{18}\mathrm{O}/{}^{16}\mathrm{O}$ in the sample and $R_\text{std}$ in the standard,

$$
\delta^{18}\mathrm{O}=\frac{R}{R_\text{std}}-1 ,
$$

usually multiplied by 1000 and quoted in parts per thousand (‰). The quantity $\delta\mathrm{D}$ is defined in the same way from $\mathrm{D}/\mathrm{H}$. For water the standard is Vienna Standard Mean Ocean Water (VSMOW), with ratios $2005.2\times10^{-6}$ for oxygen and $155.76\times10^{-6}$ for hydrogen. Carbonates are often referred to a different standard, so the material and scale must be stated.

A sample with $\delta^{18}\mathrm{O}=-35$‰ has $R=0.965\times2005.2\times10^{-6}=1935\times10^{-6}$. Mass spectrometers and laser absorption instruments measure sample and standard in alternation: the difference of two ratios is known far better than either absolute value. The basic idea of isotopes is covered in [atoms, elements and isotopes](../../general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes.md).

## Why phases fractionate

The **fractionation factor** between liquid and vapour in equilibrium is

$$
\alpha=\frac{R_\text{liquid}}{R_\text{vapour}} .
$$

A heavier molecule vibrates and librates at lower frequency. Its zero-point energy in the bonded liquid is lower, it is held a little more tightly, and its vapour pressure is slightly smaller. So $\alpha>1$. The effect weakens as temperature rises, because thermal energy swamps the difference between quantum levels.

| Temperature | $\alpha$ for $^{18}\mathrm{O}$ | $\alpha$ for D |
|---|---|---|
| $0\,^\circ\mathrm{C}$ | 1.0117 | 1.112 |
| $20\,^\circ\mathrm{C}$ | 1.0098 | 1.085 |

The values are computed from empirical fits to laboratory measurements, quoted here without proof. With $T$ in kelvin,

$$
\begin{aligned}
1000\ln\alpha_{18}&=-2.0667-0.4156\,\frac{10^3}{T}+1.137\,\frac{10^6}{T^2},\\
1000\ln\alpha_\mathrm{D}&=52.612-76.248\,\frac{10^3}{T}+24.844\,\frac{10^6}{T^2}.
\end{aligned}
$$

Other published fits differ by about 0.001 in $\alpha_\mathrm{D}$.

Vapour in equilibrium with sea water ($\delta=0$) at $20\,^\circ\mathrm{C}$ has $\delta^{18}\mathrm{O}=1/1.0098-1=-9.7$‰. Real evaporation is not in full equilibrium. Light molecules also diffuse faster through the air above the sea, a *kinetic* effect that depletes the vapour somewhat more.

## Rain-out as a distillation

Follow a parcel of moist air as it cools. Let $N$ be the amount of light water vapour in it and $R$ its isotope ratio, so that the heavy vapour is $RN$. Assume that condensate forms in equilibrium with the vapour, is removed at once, and that no new vapour enters. When $\dd N$ (negative) of light water is lost, the heavy water lost has ratio $\alpha R$:

$$
\dd(RN)=\alpha R\,\dd N .
$$

Expanding the left side, $R\,\dd N+N\,\dd R=\alpha R\,\dd N$, hence

$$
\frac{\dd R}{R}=(\alpha-1)\,\frac{\dd N}{N}.
$$

With $\alpha$ constant, integrating from the initial state $(R_0,N_0)$ gives the **Rayleigh equation**

$$
\frac{R}{R_0}=f^{\,\alpha-1},\qquad f=\frac{N}{N_0},
$$

where $f$ is very nearly the fraction of vapour remaining. The precipitation formed at that moment has ratio $\alpha R$. As $f$ falls, both become steadily poorer in heavy isotopes.

**Worked example.** Start with the vapour above, at $-9.7$‰, and use $\alpha=1.0117$ throughout.

- First rain ($f=1$): $1.0117\times0.9903-1=+1.9$‰.
- After 80% of the vapour is gone ($f=0.2$): the vapour is at $0.9903\times0.2^{0.0117}-1=-28.2$‰ and the rain at $-16.8$‰.
- After 90% is gone ($f=0.1$): the vapour is at $-36.0$‰ and the rain at $-24.7$‰.

Polar snow has values near $-30$‰ and lower, so it needs more than 90% rain-out in this model. A rise of $\alpha$ in the cold, and the change from rain to snow, make the depletion stronger. If the condensate stayed in the cloud and kept exchanging with the vapour, the depletion would be much smaller: removal is essential.

## From isotopes to temperature

How much vapour remains is controlled by temperature, since cold air holds less. If the parcel stays saturated and its pressure changes little, $f$ follows the saturation vapour pressure, and the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) gives

$$
\frac{\dd\ln f}{\dd T}\approx\frac{L_v}{R_vT^2},
$$

with $L_v\approx2.5\times10^6\unit{J/kg}$ and $R_v=461.5\unit{J/(kg\,K)}$. At $273\unit{K}$ this is $0.073\unit{K^{-1}}$. For the precipitation $\delta\approx\ln(R/R_\text{std})$ as long as $\delta$ is small, so at constant $\alpha$

$$
\frac{\dd\delta}{\dd T}\approx(\alpha-1)\,\frac{L_v}{R_vT^2}=11.7\times0.073\approx0.85
$$

in ‰ per degree. The observed relation between places, comparing mean $\delta^{18}\mathrm{O}$ of snow with mean temperature, is linear with a slope of $0.67$ in Greenland and $0.76$ in East Antarctica. The estimate lands within about 30% of both, but part of the agreement is luck. It was evaluated at $0\,^\circ\mathrm{C}$; in colder air both $\alpha-1$ and $L/(R_vT^2)$ are larger, which steepens the slope, while the air where snow forms varies less in temperature than the surface below it, which flattens it.

Applying such a **spatial slope** to changes in time is a separate assumption. Temperatures still preserved in the Greenland ice indicate about $0.33$‰ per degree between glacial and interglacial climates. A change of $5$‰ then means $15\,^\circ\mathrm{C}$, not $7.5\,^\circ\mathrm{C}$. The value of $\delta$ depends on the temperature *difference* between source and site, on the season in which snow falls and on the moisture path, and all of these changed. If source and site cool together, $\delta$ changes less than the site temperature alone would suggest.

## Two isotopes: the water line

Dividing the two Rayleigh equations in differential form gives

$$
\frac{\dd\,\delta\mathrm{D}}{\dd\,\delta^{18}\mathrm{O}}=\frac{\alpha_\mathrm{D}-1}{\alpha_{18}-1}\cdot\frac{1+\delta\mathrm{D}}{1+\delta^{18}\mathrm{O}} .
$$

For the first vapour at $20\,^\circ\mathrm{C}$ this is $(85/9.8)\times(0.9217/0.9903)\approx8.1$. Worldwide, rain and snow scatter around

$$
\delta\mathrm{D}=8\,\delta^{18}\mathrm{O}+10
$$

in ‰, the **global meteoric water line**. The intercept comes from the kinetic effect during evaporation; pure equilibrium with sea water would give a value close to zero. For a single sample $d=\delta\mathrm{D}-8\,\delta^{18}\mathrm{O}$ is the **deuterium excess**. It carries information on the humidity, temperature and wind of the ocean area where the moisture evaporated, which helps correct the temperature estimate.

![(a) Rayleigh distillation: $\delta^{18}\mathrm{O}$ of the remaining vapour and of the precipitation formed at each moment, against the fraction of vapour left, for $\alpha=1.0117$ and initial vapour at -9.7 per mil. (b) Temperature change inferred from a given isotope change with the spatial slopes 0.67 and 0.76 and with the slope 0.33 per mil per degree from borehole temperatures.](../../../figures/climate-science/paleoclimate/rayleigh-distillation-and-slopes.svg)

## The ocean side: ice volume

Ice sheets built from light snow leave the ocean slightly heavy. Shells of foraminifera record this, together with the temperature of the water, since carbonate takes up about $0.22$‰ more for each degree of cooling. The mass balance, which gives roughly $1$‰ for the last glacial maximum, is worked out in [marine sediment cores and foraminifera](marine-sediment-cores.md). Cold climates thus appear as *low* values in ice and *high* values in shells.

## Common mistakes

- **Calling $\delta$ a concentration.** It is a relative difference of ratios; a negative value means depletion compared with the standard.
- **Using one slope everywhere.** The conversion depends on place, time scale and archive; its [calibration](paleoclimate-proxies.md) is part of the result.
- **Forgetting what was sampled.** Oxygen in the ice records snow formation; oxygen in the trapped air of the same [ice core](ice-cores.md) records something else, mainly the biosphere and ice volume.
- **Confusing equilibrium and kinetic effects.** The equilibrium effect compares phases that exchange freely; kinetic effects, as in the [kinetic isotope effect](../../physical-chemistry/chemical-kinetics/kinetic-isotope-effect.md), arise when a one-way process is faster for the light species.
