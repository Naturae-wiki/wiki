---
id: geophysics/atmosphere-and-ocean/atmospheric-thermodynamics
title: Atmospheric thermodynamics
summary: Thermodynamics of moist air, including lapse rates, stability and potential temperature.
prerequisites: []
tags: [atmosphere, meteorology, lapse-rate, stability, potential-temperature, convection]
aliases: [termodinamica dell'atmosfera, termodinamica atmosferica]
references:
  - title: Lapse rate
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lapse_rate
    license: CC-BY-SA-4.0
    note: Checked the dry rate g/c_p (9.8 K/km), the saturated rate and its typical range, the 6.5 K/km standard atmosphere, the stability classes and the constants for air and water.
  - title: Potential temperature
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Potential_temperature
    license: CC-BY-SA-4.0
    note: Checked the definition, the 1000 hPa reference pressure, conservation in adiabatic motion and the link between the vertical gradient of potential temperature and stability.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Air near the ground is warm and air high up is cold: on a mountain the temperature falls by roughly six or seven degrees for every kilometre of height. The reason is not that the upper air is farther from the warm ground. It is that pressure falls with height, and air that rises expands, does work on its surroundings and cools. Atmospheric thermodynamics applies the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md) to a small imaginary blob of air, a *parcel*, as it moves up and down. From that one idea come the rates at which rising air cools (the *lapse rates*), the test for whether the atmosphere will overturn in convection, and the quantity meteorologists use to label air that has moved without exchanging heat, the *potential temperature*.

## The idea in words

Picture a parcel big enough to have a temperature but small enough not to disturb the air around it. Two assumptions make it simple. Its pressure always equals that of the air around it, because pressure differences even out at the speed of sound. And it exchanges no heat with its surroundings, because mixing and radiation are slow compared with the minutes it takes to rise a kilometre. A parcel moving up therefore follows an [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md): it expands into lower pressure and cools.

Whether the atmosphere is calm or convecting depends on a comparison. Lift a parcel a little. If it ends up colder, hence denser, than the air now around it, it sinks back: the air is *stable*. If it ends up warmer, it keeps rising: the air is *unstable*, and convection, thermals and thunderstorms follow. Water vapour complicates the picture in an important way. Once a rising parcel cools to saturation, vapour condenses into cloud and releases latent heat, so a cloudy parcel cools more slowly than a dry one.

## Precise statement

The atmosphere is close to hydrostatic balance: the pressure $p$ at height $z$ supports the weight of the air above,

$$
\frac{\dd p}{\dd z} = -\rho g
$$

with $\rho$ the air density and $g = 9.81\unit{m/s^2}$. Dry air is an [ideal gas](../../thermodynamics/temperature-and-heat/ideal-gas-law.md), $p = \rho R_d T$, with specific gas constant $R_d = 287\unit{J/(kg\,K)}$ and [specific heat](../../thermodynamics/first-law/specific-heats-of-gases.md) at constant pressure $c_p \approx 1004\unit{J/(kg\,K)}$.

- The **dry adiabatic lapse rate**, the rate at which an unsaturated parcel cools as it rises, is
$$
\Gamma_d = \frac{g}{c_p} \approx 9.8\unit{K/km}.
$$
- The **potential temperature** of air at temperature $T$ and pressure $p$ is the temperature it would have if brought adiabatically to the reference pressure $p_0 = 1000\unit{hPa}$:
$$
\theta = T\left(\frac{p_0}{p}\right)^{\kappa},\qquad \kappa = \frac{R_d}{c_p} \approx 0.286.
$$
It does not change during dry adiabatic motion.
- **Stability.** If the surrounding temperature falls with height at the rate $\Gamma = -\dd T/\dd z$ (the *environmental lapse rate*), dry air is stable when $\Gamma < \Gamma_d$, equivalently $\dd\theta/\dd z > 0$, and unstable when $\Gamma > \Gamma_d$. A parcel displaced in stable air oscillates at the **Brunt–Väisälä frequency** $N$, with
$$
N^2 = \frac{g}{T}(\Gamma_d - \Gamma) = \frac{g}{\theta}\frac{\dd\theta}{\dd z}.
$$
- A saturated parcel cools at the smaller **saturated adiabatic lapse rate** $\Gamma_s$, which depends on temperature and pressure and ranges from about $4\unit{K/km}$ in warm, moist air near the ground to nearly $\Gamma_d$ in cold air aloft.

## Where it comes from

**Dry lapse rate.** For a unit mass of gas, the first law with no heat added reads $\dd q = c_p\,\dd T - \dd p/\rho = 0$; the second term is the enthalpy form of the work, using $\dd h = c_p\,\dd T$ for an ideal gas. Because the parcel's pressure equals the surrounding pressure, $\dd p = -\rho_\text{env} g\,\dd z$, and since the parcel's density is almost that of its surroundings, $\dd p/\rho = -g\,\dd z$. So $c_p\,\dd T = -g\,\dd z$, which gives $\dd T/\dd z = -g/c_p$. The rising parcel converts enthalpy into potential energy at a fixed rate per metre.

**Potential temperature.** Divide the same first law by $T$ and use $1/\rho = R_d T/p$: $c_p\,\dd T/T = R_d\,\dd p/p$. Integrating from $(T, p)$ to $(\theta, p_0)$ gives $\ln(\theta/T) = \kappa\ln(p_0/p)$, the formula above, which is Poisson's law for an ideal gas written for the atmosphere. Since $c_p\,\dd\ln\theta$ is exactly the change in the [entropy of an ideal gas](../../thermodynamics/second-law/entropy-of-an-ideal-gas.md) per unit mass, surfaces of constant $\theta$ are surfaces of constant entropy, and adiabatic motion stays on them.

**Stability and the buoyancy oscillation.** Lift a parcel from height $z$ by a small distance $\delta z$. It cools to $T - \Gamma_d\,\delta z$, while the surroundings at the new height are at $T - \Gamma\,\delta z$. At equal pressure the density is inversely proportional to temperature, so the upward buoyant force per unit mass is $g(T_\text{parcel} - T_\text{env})/T_\text{env}$, and

$$
\frac{\dd^2\,\delta z}{\dd t^2} = -\frac{g}{T}(\Gamma_d - \Gamma)\,\delta z = -N^2\,\delta z.
$$

If $N^2 > 0$ this is the equation of a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md); if $N^2 < 0$ the displacement grows exponentially. Differentiating $\ln\theta = \ln T + \kappa\ln(p_0/p)$ with respect to $z$ and using hydrostatic balance gives $\frac{1}{\theta}\frac{\dd\theta}{\dd z} = \frac{1}{T}\left(\frac{\dd T}{\dd z} + \frac{g}{c_p}\right) = \frac{\Gamma_d - \Gamma}{T}$, the second form of $N^2$.

**Saturated lapse rate.** Once the parcel is saturated, a rise $\dd z$ condenses vapour of mass $-\dd r_s$ per unit mass of dry air, where $r_s$ is the saturation mixing ratio, and releases heat $-L\,\dd r_s$ with $L = 2.50\times10^{6}\unit{J/kg}$. The energy balance becomes $c_p\,\dd T + L\,\dd r_s = -g\,\dd z$. The [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) gives how fast $r_s$ falls as the parcel cools, and working it through yields

$$
\Gamma_s = g\,\frac{1 + \dfrac{L r_s}{R_d T}}{c_p + \dfrac{L^2 r_s}{R_v T^2}}
$$

with $R_v = 461.5\unit{J/(kg\,K)}$ the gas constant of water vapour. When $r_s \to 0$ the formula returns $\Gamma_d$.

## Worked example: a rising parcel

Air at the ground has temperature $25\unit{^\circ C}$ ($298.15\unit{K}$), pressure $1000\unit{hPa}$ and dew point $15\unit{^\circ C}$.

**Dry ascent.** Lifted to $850\unit{hPa}$ without saturating, it reaches $T = 298.15 \times 0.85^{0.286} = 284.6\unit{K}$, or $11.5\unit{^\circ C}$. Its potential temperature stays $298.15\unit{K}$. Hydrostatic balance with the mean temperature $291.4\unit{K}$ puts $850\unit{hPa}$ at $(R_d\bar T/g)\ln(1000/850) = 1.39\unit{km}$, and $9.8\unit{K/km}\times1.39\unit{km} = 13.5\unit{K}$, the same cooling.

**Condensation level.** The parcel's vapour content is fixed while it is unsaturated, but the saturation value falls as it cools. A step-by-step calculation finds saturation at $1.26\unit{km}$ and $12.7\unit{^\circ C}$, where the cloud base forms. The forecaster's rule of about $125\unit{m}$ per degree of difference between temperature and dew point gives $1.25\unit{km}$.

**Saturated ascent.** Above cloud base the formula gives $\Gamma_s = 4.2\unit{K/km}$ for saturated air at $20\unit{^\circ C}$ and $1000\unit{hPa}$, $5.8\unit{K/km}$ at $0\unit{^\circ C}$ and $700\unit{hPa}$, and $7.7\unit{K/km}$ at $-20\unit{^\circ C}$ and $500\unit{hPa}$.

**Stability of the standard atmosphere.** With $\Gamma = 6.5\unit{K/km}$ at $T = 288\unit{K}$, $N^2 = (9.81/288)(9.77 - 6.5)\times10^{-3} = 1.1\times10^{-4}\unit{s^{-2}}$, so $N = 0.011\unit{s^{-1}}$ and a displaced dry parcel oscillates with a period $2\pi/N \approx 10\unit{min}$. Because $6.5\unit{K/km}$ lies between the saturated and dry rates, this atmosphere is *conditionally unstable*: stable for dry air, unstable for saturated air.

![Temperature against height for the parcel of the example (solid) and for surroundings cooling at 6.5 K/km (dashed). Below the condensation level at 1.26 km the parcel follows the dry adiabat; above it, the saturated adiabat, which is much less steep at first and then bends towards the dry rate as the air gets colder](../../../figures/geophysics/atmosphere-and-ocean/parcel-lapse-rates.svg)

The figure shows the consequence. In this simple calculation the saturated parcel stays slightly colder than its surroundings up to about $4.5\unit{km}$, becomes slightly warmer between there and $6.3\unit{km}$, and is colder again above. A small extra push or a warmer start would release a cumulus cloud.

## Checks

- **Dimensions.** $g/c_p$ has units of $(\mathrm{m/s^2})/(\mathrm{J/(kg\,K)}) = \mathrm{K/m}$, and $N^2 = (g/T)\times(\mathrm{K/m})$ has units of $\mathrm{s^{-2}}$.
- **Dry limit.** With $r_s = 0$ the saturated rate reduces to $g/c_p$; in cold air $r_s$ is tiny and $\Gamma_s$ approaches $\Gamma_d$, as the numbers show.
- **Neutral case.** If the environment cools at exactly $\Gamma_d$, then $\theta$ is constant with height and $N = 0$: a displaced parcel stays where it is put. This is the well-mixed state that daytime convection produces near the ground.
- **Consistency.** The dry ascent above gives the same cooling whether computed from $\theta$ or from $\Gamma_d$ and the hydrostatic height.

## Common mistakes

- **Confusing the environmental and the adiabatic lapse rates.** $\Gamma$ describes the air that is there, set by radiation, weather and history; $\Gamma_d$ and $\Gamma_s$ describe what a moving parcel does. Stability is the comparison of the two.
- **Thinking any fall of temperature with height means instability.** Air that cools upwards at $6.5\unit{K/km}$ is stable for dry parcels, and an inversion, where temperature rises with height, is very stable. What matters is the gradient of $\theta$, not of $T$.
- **Assuming the atmosphere cools because it is far from the ground.** The cooling of rising air comes from expansion; the ground heating the lowest layer is what drives the convection.
- **Using one saturated lapse rate everywhere.** $\Gamma_s$ varies by a factor of two across the troposphere.
- **Forgetting the limits of the parcel model.** Real parcels mix with their surroundings, carry the weight of condensed water, and contain vapour, which makes moist air slightly lighter than dry air at the same temperature. Careful work uses the *virtual temperature* to include that last effect.

## Connections

The page combines the [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md) and [specific heats of gases](../../thermodynamics/first-law/specific-heats-of-gases.md) with hydrostatic balance, and uses the [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) for the moist case. The Brunt–Väisälä frequency links it to the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). *Atmospheric dynamics* uses potential temperature and $N$ to describe winds, gravity waves and fronts, and *cloud physics* starts at the condensation level found here and follows the droplets that form. The same reasoning, with a different equation of state, applies to the ocean, and to the deep layers of the planet described in [Earth's internal structure](../solid-earth/earths-internal-structure.md), where slowly convecting rock follows an adiabatic temperature gradient.
