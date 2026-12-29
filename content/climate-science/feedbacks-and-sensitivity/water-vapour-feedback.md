---
id: climate-science/feedbacks-and-sensitivity/water-vapour-feedback
title: "Water vapour feedback"
summary: "Why warmer air holds more water vapour, the Clausius-Clapeyron rate of about seven percent per kelvin, and its amplifying effect."
prerequisites: [climate-science/feedbacks-and-sensitivity/climate-feedbacks, thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation]
tags: [climate, feedback, water-vapour, humidity, radiation]
aliases: [retroazione del vapore acqueo, feedback del vapore acqueo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate change feedbacks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_feedbacks"
    license: "CC-BY-SA-4.0"
    note: "Feedback strength 1.85 ± 0.32 (satellites) and 1.77 ± 0.20 W/m2/K (models), gain about 0.5, relative humidity steady over oceans and falling over land, sign convention."
  - title: "Effects of climate change on the water cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effects_of_climate_change_on_the_water_cycle"
    license: "CC-BY-SA-4.0"
    note: "Saturation pressure up 7% per degree; IPCC AR5: tropospheric vapour up 3.5% in 40 years, consistent with 0.5 °C of warming."
  - title: "Greenhouse gas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenhouse_gas"
    license: "CC-BY-SA-4.0"
    note: "Water vapour's share of the greenhouse effect, 41-67%, and its residence time of about nine days."
---

Water vapour is the most important greenhouse gas in the Earth's atmosphere, yet it does not start climate changes by itself. The amount in the air is set by temperature: evaporation supplies water, and rain and snow remove whatever the air cannot keep. If something else warms the planet, such as added carbon dioxide or a brighter Sun, the air comes to hold more vapour, the vapour traps more infrared radiation, and the planet warms further. The original push is amplified. This is the **water vapour feedback**, the strongest amplifying feedback among the fast ones.

The loop does not run away under present conditions, because a warmer planet also radiates more. The feedback cancels part of that extra loss, not all of it.

## Why vapour follows temperature

A molecule of water stays in the air for about nine days. Extra vapour added by irrigation or by burning fuel therefore rains out quickly, while extra carbon dioxide stays and accumulates. This is why vapour is treated as a *feedback* and carbon dioxide as a *forcing*, although vapour accounts for the larger part of the greenhouse effect, between $41$ and $67\,\%$ depending on whether clouds are present and on how overlapping absorption is shared out.

The upper limit to the vapour content is the saturation pressure $e_s(T)$, in pascals. The [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md), with vapour treated as an ideal gas and the volume of the liquid neglected, gives

$$
\frac{1}{e_s}\frac{\dd e_s}{\dd T}=\frac{L_v}{R_vT^2},
$$

where $L_v\approx2.5\times10^6\unit{J/kg}$ is the latent heat of vaporization and $R_v=461.5\unit{J\,kg^{-1}\,K^{-1}}$ the gas constant of water vapour. At $288\unit{K}$, close to the mean surface temperature, the right side is $0.065\unit{K^{-1}}$: $6.5\,\%$ per kelvin. At $273\unit{K}$ it is $7.3\,\%$, and at $250\unit{K}$ $8.7\,\%$. The usual figure of seven per cent per kelvin is the value for the lower troposphere.

Saturation is only a ceiling. The actual vapour pressure is $e=\mathcal H e_s(T)$, with $\mathcal H$ the relative humidity (see [humidity variables](../../meteorology/atmosphere/atmospheric-humidity-variables.md)). If $\mathcal H$ stays the same as the climate warms, $e$ rises at the same fractional rate as $e_s$. That $\mathcal H$ changes little is not a law of thermodynamics. It is a result of models and observations, which is explained by the circulation: air is dried when it rises, cools and rains, and the temperature at which that happens fixes its later vapour content. Over the oceans relative humidity has indeed stayed nearly constant. Over land, which warms faster than the sea that supplies its moisture, it has declined since about the year 2000.

## From vapour to radiation

Why does more vapour reduce the infrared leaving the Earth? Consider a wavelength that vapour absorbs strongly. Space receives photons mainly from the level above which so little vapour remains that they can escape. Let $W(z)$ be the mass of vapour above height $z$, per unit area:

$$
W(z)=\int_z^{\infty}\rho_v\,\dd z'=\int_z^{\infty}\frac{\mathcal H e_s(T)}{R_vT}\,\dd z' .
$$

Assume that $\mathcal H$ is uniform and that temperature falls with height at a constant rate $\Gamma$, so that $\dd z'=-\dd T/\Gamma$. Changing variable,

$$
W=\frac{\mathcal H}{R_v\Gamma}\int_0^{T(z)}\frac{e_s(T')}{T'}\,\dd T' .
$$

The height has disappeared. The vapour lying above a level depends *only on the temperature of that level*. The emission to space at this wavelength comes from where $W$ has a fixed value, hence from a fixed temperature. When the surface warms, that level simply moves up, and the emission in the strongly absorbing bands does not increase at all. This is an idealization: it ignores, for example, the dependence of absorption on air pressure.

Without the feedback, the whole planet would answer a warming $\Delta T$ by emitting an extra $\lambda_0\Delta T$, with $\lambda_0\approx3.3\unit{W\,m^{-2}\,K^{-1}}$ (the slope of $0.61\,\sigma T^4$ at $288\unit{K}$, where $0.61$ is the effective emissivity of the Earth). With it, the bands filled by vapour stop contributing. The extra loss that remains passes through the more transparent parts of the spectrum, chiefly the *atmospheric window*. In reality the lapse rate also changes, which modifies the argument and is the subject of the [lapse rate feedback](lapse-rate-feedback.md).

![(a) Fractional increase of the saturation vapour pressure per kelvin, over liquid water, against temperature. (b) Vapour above a given height for surface temperatures of 288 K and 291 K, with relative humidity 0.75 and a lapse rate of 6.5 K/km. The dots mark where 1 kg/m² remains above: the level is higher in the warmer case but has the same temperature, 249 K.](../../../figures/climate-science/feedbacks-and-sensitivity/vapour-and-emission-level.svg)

## Worked example: moving the emission level

Take $\mathcal H=0.75$, $\Gamma=6.5\unit{K/km}$ and a surface at $288\unit{K}$, where the formula above gives $e_s\approx1.70\unit{kPa}$. Because $e_s$ grows so fast, the integral is dominated by its upper end and is close to $e_sR_vT/L_v$, so the total column is

$$
W(0)\approx\frac{\mathcal H e_sT}{\Gamma L_v}=\frac{0.75\times1700\times288}{6.5\times10^{-3}\times2.5\times10^6}\approx23\unit{kg/m^2}.
$$

A numerical integration gives $21.5\unit{kg/m^2}$, a layer of about $2\unit{cm}$ of liquid water. Now suppose, for illustration, that a certain band becomes opaque when $1\unit{kg/m^2}$ lies above. Numerically, this happens at $5.97\unit{km}$, where the temperature is $249.2\unit{K}$.

Warm the surface to $291\unit{K}$. The column grows to $26.4\unit{kg/m^2}$, by $23\,\%$ or about $7\,\%$ per kelvin. The level with $1\unit{kg/m^2}$ above it rises to $6.43\unit{km}$, and its temperature is again $249.2\unit{K}$. Had the vapour stayed fixed, the level would have remained at $5.97\unit{km}$ and warmed by the full $3\unit{K}$.

**Check against observation.** The IPCC's Fifth Assessment Report (2013) concluded that tropospheric vapour had increased by $3.5\,\%$ in about 40 years, during a warming of about $0.5\unit{K}$. The formula predicts $0.5\times6.5\,\%\approx3.3\,\%$.

## How strong it is

Write the change of the net downward flux at the top of the atmosphere as $\Delta N=\Delta F+\lambda\,\Delta T$, as in [climate feedbacks](climate-feedbacks.md), so that a positive term in $\lambda$ amplifies. Because absorption by the bands grows roughly as the logarithm of the vapour amount $q$, the outgoing infrared falls by about $k\,\Delta\ln q$, and

$$
\lambda_{wv}=k\,\frac{\dd\ln q}{\dd T}\approx k\,\frac{L_v}{R_vT^2}.
$$

Calculations based on satellite observations give $\lambda_{wv}=1.85\pm0.32\unit{W\,m^{-2}\,K^{-1}}$, and models $1.77\pm0.20$. The first value implies $k\approx1.85/0.065\approx28\unit{W/m^2}$, or about $20\unit{W/m^2}$ for each doubling of vapour.

For a doubling of carbon dioxide, $\Delta F\approx3.7\unit{W/m^2}$. At equilibrium $\Delta N=0$:

- with the basic response alone, $\Delta T=3.7/3.3\approx1.1\unit{K}$;
- adding the vapour feedback, $\Delta T=3.7/(3.3-1.85)\approx2.6\unit{K}$.

The gain is $g=1.85/3.3\approx0.56$ and the amplification $1/(1-g)\approx2.3$. This agrees with the common statement that vapour roughly doubles the warming due to carbon dioxide alone. The calculation isolates one feedback: the lapse rate gives back part of the gain, while clouds and ice add to it.

## How certain it is

That vapour increases with temperature at close to $7\,\%$ per kelvin is well established, by theory and by satellites, radiosondes and surface stations. That the feedback is positive and large is equally well supported, since independent estimates from models and observations agree within their errors. Less certain are small changes of relative humidity, above all in the dry upper troposphere of the subtropics, where little vapour is present but its radiative effect is large.

## Common mistakes

- **"Vapour is the main greenhouse gas, so carbon dioxide does not matter."** Vapour amplifies a change, but its amount is set by temperature, which the long-lived gases help to fix.
- **"Positive feedback means runaway."** Runaway needs a total gain of one or more. Here the gain is about half.
- **Applying seven per cent per kelvin to rainfall.** Global precipitation is limited by the energy available for evaporation and grows more slowly than vapour; see [changes in the water cycle](../observed-and-projected-change/changes-in-the-water-cycle.md).
- **Saying that air "holds" vapour like a sponge.** Saturation is a property of water in equilibrium with its vapour, and would be nearly the same without air.

The feedback enters every estimate of [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md).
