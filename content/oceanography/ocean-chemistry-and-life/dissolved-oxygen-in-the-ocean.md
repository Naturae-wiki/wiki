---
id: oceanography/ocean-chemistry-and-life/dissolved-oxygen-in-the-ocean
title: "Dissolved oxygen and oxygen minimum zones"
summary: "Oxygen solubility, ventilation and respiration, oxygen minimum zones and the observed deoxygenation of the ocean."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity, oceanography/seawater/thermocline-and-pycnocline]
tags: [dissolved-oxygen, oxygen-minimum-zone, ventilation, respiration, deoxygenation]
aliases: [ossigeno disciolto nell'oceano, zona di minimo di ossigeno, deossigenazione degli oceani]
references:
  - title: "Oxygen minimum zone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oxygen_minimum_zone"
    license: "CC-BY-SA-4.0"
    note: "Depth range 200-1500 m, normal 4-6 mg/L and below 2 mg/L in the zones, 80-90% of the organic flux consumed above 1000 m, denitrification."
  - title: "Ocean deoxygenation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_deoxygenation"
    license: "CC-BY-SA-4.0"
    note: "Loss of 1-2% since mid-century, 119-680 Tmol per decade, share due to solubility, projections, share of ocean volume, coastal sites."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Almost every animal in the sea breathes oxygen that entered the water, or was produced by photosynthesis, near the surface. Below the lit layer there is no photosynthesis, so a parcel of deep water lives on what it took with it when it sank, like a diver with a tank. Bacteria use up the tank as they feed on organic matter falling from above. Oxygen at any depth records two things: how much the water held at the surface, and how much has been breathed since.

This explains a curious fact. The poorest water is not at the bottom, the farthest place from the air, but a few hundred metres down.

## Solubility: the starting amount

Water in contact with air exchanges oxygen until the partial pressures are equal. The equilibrium concentration, the **solubility** $O_\text{sat}$, is given in $\unit{\mu mol/kg}$. It decreases with temperature and with [salinity](../seawater/seawater-composition-and-salinity.md). For moist air at one atmosphere, the fit used in the [TEOS-10 toolbox](https://www.teos-10.org/pubs/gsw/html/gsw_O2sol_SP_pt.html) gives, in $\unit{\mu mol/kg}$:

| Temperature (°C) | salinity 0 | salinity 35 |
|---|---|---|
| 0 | 457 | 348 |
| 10 | 353 | 275 |
| 20 | 285 | 225 |

Warmer molecules escape more easily from the liquid, and salt ions bind water molecules that would otherwise make room for the gas. Cold polar water at $0\unit{^\circ C}$ can thus leave the surface with about $1.7$ times as much oxygen as tropical water at $27\unit{^\circ C}$ holds ($200\unit{\mu mol/kg}$).

For conversions, $1\unit{mg/L}$ of $\mathrm{O_2}$ is $1000/32=31\unit{\mu mol/L}$, or about $30.5\unit{\mu mol/kg}$ in seawater. A common threshold for **hypoxia**, harmful to many animals, is $2\unit{mg/L}$, or $61\unit{\mu mol/kg}$; tolerance varies widely between species. **Anoxic** water has no measurable oxygen.

Surface water is usually within a few per cent of saturation. Bubbles and photosynthesis can push it above, rapid cooling or upwelling below.

## Respiration and age

**Ventilation** is the renewal of interior water by water that has been in contact with the air. It happens where dense surface water sinks or slides along sloping density surfaces beneath the [pycnocline](../seawater/thermocline-and-pycnocline.md). After that, respiration takes over.

The **apparent oxygen utilisation** is

$$
\text{AOU}=O_\text{sat}(T,S)-O .
$$

It measures the oxygen consumed since the last contact with the air, *if* the water was then saturated. Water that sank under ice or in fast convection may have been undersaturated, so AOU tends to overestimate the respiration.

If a parcel does not mix, and respiration removes oxygen at a rate $R$, then after a time $\tau$

$$
O=O_\text{sat}-R\,\tau .
$$

**Example.** Suppose that $2\unit{mol}$ of organic carbon sink below $100\unit{m}$ per square metre each year (an assumed, moderate value). Oxidising it takes $138/106$ molecules of $\mathrm{O_2}$ per carbon atom, the [Redfield proportion](nutrients-in-the-ocean.md), or $2.6\unit{mol}$ of oxygen. About $80$ to $90\%$ of the flux is consumed above $1000\unit{m}$. With $85\%$ over a layer of $900\unit{m}$,

$$
R=\frac{0.85\times2.6\unit{mol/m^2}}{900\unit{m}\times1025\unit{kg/m^3}}\approx2.4\unit{\mu mol/kg}\ \text{per year}.
$$

Water that left the surface saturated at $8\unit{^\circ C}$, with $287\unit{\mu mol/kg}$, would be exhausted after $287/2.4=120$ years. Mid-depth water with a much shorter ventilation time stays well oxygenated; water isolated for a century becomes nearly anoxic. Deeper, at a few per cent of this rate, oxygen can last for more than a thousand years.

## Why there is a minimum

The flux of sinking particles falls steeply with depth, so most of the consumption is just below the surface layer. Supply comes from two sides: from above by mixing, and from below by cold water that sank in polar regions. A simple model shows how a minimum arises between them.

Let $z$ be depth, positive downward. Water rises slowly with speed $w$, mixes vertically with diffusivity $K$, and loses oxygen at the rate $J\,e^{-z/\ell}$. In a steady state, with no horizontal supply,

$$
K\,\frac{\dd^2O}{\dd z^2}+w\,\frac{\dd O}{\dd z}=J\,e^{-z/\ell}.
$$

Without respiration the solutions are a constant and $e^{-z/L}$, with $L=K/w$. Trying $c\,e^{-z/\ell}$ for the forced part gives

$$
c\left(\frac K{\ell^2}-\frac w\ell\right)=J\quad\Longrightarrow\quad c=\frac{J\,\ell^2}{K\,(1-\ell/L)} .
$$

With $O=O_0$ at $z=0$, the base of the surface layer, and $O\to O_\infty$ at depth,

$$
O=O_\infty+(O_0-O_\infty-c)\,e^{-z/L}+c\,e^{-z/\ell}.
$$

Take $O_0=220$ and $O_\infty=150\unit{\mu mol/kg}$, $\ell=300\unit{m}$, $L=900\unit{m}$ and $K=4.8\times10^{-5}\unit{m^2/s}=1500\unit{m^2/yr}$. These are illustrative values. For $J=4.4\unit{\mu mol/kg}$ per year, $c=400$. Setting the derivative to zero gives the minimum at

$$
z=\frac{\ln\!\left(\dfrac{400\times900}{330\times300}\right)}{1/300-1/900}\unit{m}=580\unit{m},
$$

where $O=35\unit{\mu mol/kg}$. This depth is inside the observed range. With half the respiration, the minimum lies at $690\unit{m}$ with $110\unit{\mu mol/kg}$. If $J=0$, then $c=0$ and the profile falls steadily from $220$ to $150$ with no minimum: respiration is essential.

![Left: solubility of oxygen in water in equilibrium with moist air at one atmosphere, computed with the TEOS-10 toolbox. Right: steady oxygen profiles from the model in the text, for no respiration, J = 2.2 and J = 4.4 micromoles per kilogram per year; the shaded band is below 2 mg/L. Depth is measured from the base of the surface layer.](../../../figures/oceanography/ocean-chemistry-and-life/oxygen-solubility-and-minimum.svg)

## Oxygen minimum zones

A weak minimum exists over much of the ocean. An **oxygen minimum zone** (OMZ) is a region where it becomes intense. The zones lie at depths of about $200$ to $1500\unit{m}$, mainly on the eastern sides of the tropical Pacific and Atlantic and in the northern Indian Ocean. While intermediate water commonly holds $4$ to $6\unit{mg/L}$, in them it falls below $2$, and in places below what ordinary sensors can detect.

Two causes combine there. [Upwelling](../circulation/upwelling.md) brings nutrients to the surface, production is high, and much organic matter sinks. And the water below is poorly ventilated, because it lies outside the main path of the [subtropical gyres](../circulation/ocean-gyres.md). Weak supply can be enough by itself: parts of the eastern tropical North Pacific are very poor in oxygen although little organic matter falls there. OMZs contain an estimated $8\%$ of the ocean volume, a figure that depends on the threshold chosen.

When oxygen is nearly gone, microbes use nitrate instead and convert it to nitrogen gas. This *denitrification* removes a nutrient from the sea, so a small volume of water influences the fertility of a much larger one. Some animals, such as the vampire squid, are adapted to live there; many others avoid the zone or cross it briefly.

Coastal **dead zones** are different. They arise in shallow stratified water when nutrients from land feed blooms that decay near the bottom, as in the northern Gulf of Mexico.

## Observed deoxygenation

Repeated measurements show that the ocean has lost roughly $1$ to $2\%$ of its oxygen since the middle of the twentieth century. Estimates of the rate range from $119$ to $680\unit{Tmol}$ per decade, which shows how uneven the early data are. The decline is well established; its exact size is not.

*How large is this?* The ocean holds $1.37\times10^{21}\unit{kg}$ of water. Six decades at $680\unit{Tmol}$ make $4.1\times10^{15}\unit{mol}$, a mean change of $3.0\unit{\mu mol/kg}$. If the mean concentration is about $150\unit{\mu mol/kg}$ (assumed), this is $2\%$; the lower rate gives $0.3\%$. The average is small, but regional losses in the upper ocean are larger.

Two mechanisms act together. Warmer water holds less: near $10\unit{^\circ C}$ each degree lowers $O_\text{sat}$ by about $6\unit{\mu mol/kg}$. This accounts for about half of the loss in the upper $1000\unit{m}$. Warming at the surface also strengthens stratification and slows ventilation, so water stays longer in the dark. Climate models project a further decline, by up to about $7\%$ of the total over the next hundred years depending on emissions, but they agree less well about the future of the tropical OMZs.

## Measurement and common mistakes

Oxygen is measured in bottle samples by chemical titration, and continuously by electrodes or optical sensors on [CTD](../observing-and-climate/ctd-and-hydrographic-surveys.md) frames and on some [Argo floats](../observing-and-climate/argo-and-autonomous-platforms.md). Sensors drift and must be checked against samples or air.

- **"The deep sea has no oxygen."** Deep water is usually richer than water at $500\unit{m}$.
- **Comparing concentrations at different temperatures.** Use percentage of saturation or AOU to separate solubility from respiration.
- **Blaming warming for the existence of OMZs.** They are natural; what is changing is their size and intensity.
