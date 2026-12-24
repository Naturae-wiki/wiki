---
id: physiology/homeostasis/thermoregulation
title: "Thermoregulation"
summary: "How core body temperature is kept near a set point by balancing heat production and heat loss through skin blood flow, sweating and shivering."
prerequisites: [physiology/homeostasis/homeostasis-and-feedback]
tags: [physiology, thermoregulation, homeostasis, sweating, shivering, heat-balance]
aliases: [termoregolazione, regolazione della temperatura corporea]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Thermoregulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermoregulation"
    license: "CC-BY-SA-4.0"
    note: "Normal temperature ranges, routes of heat loss, evaporation as the only route when the air is warmer than the skin, wet-bulb limits, hypothermia below 35 degrees Celsius."
  - title: "Central control of body temperature"
    author: "S. F. Morrison"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4870994/"
    license: "CC-BY-4.0"
    note: "Preoptic hypothalamus, circuits for skin vessels, brown fat and shivering, prostaglandin E2 in fever, effect of dehydration on sweating."
  - title: "Many Ways to Rome: Exercise, Cold Exposure and Diet-Do They All Affect BAT Activation and WAT Browning in the Same Manner?"
    author: "A. K. Scheel, L. Espelage, A. Chadt"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9103087/"
    license: "CC-BY-4.0"
    note: "Non-shivering thermogenesis in brown fat through uncoupling protein 1."
---

The human body makes heat all the time, about as much as an old light bulb at rest and many times more during hard exercise. The surroundings may be freezing or hotter than the body. Yet the temperature deep inside, the **core temperature**, stays close to $37\unit{^\circ C}$. **Thermoregulation** is the set of mechanisms that achieves this, and it is one of the clearest examples of [negative feedback](homeostasis-and-feedback.md). The idea is that of a bath with the tap running: the level stays constant only if the drain lets out exactly what comes in, and the body adjusts both.

## What is kept constant

Only the core (brain, heart, liver and other deep organs) is closely regulated. Skin and limbs may be many degrees cooler, and letting them cool is itself a way of protecting the core. Average core temperature is usually quoted as near $37\unit{^\circ C}$; readings in the mouth in healthy adults run from about $36.1$ to $37.8\unit{^\circ C}$. The values vary with the person, the place and method of measurement, and the time of day. A core temperature below $35\unit{^\circ C}$ is called **hypothermia**.

## The heat balance

Energy conservation applied to the body gives the rate at which heat is stored:

$$
S = M - W - (R + C + K) - E .
$$

All terms are powers, in watts. $M$ is the metabolic rate and $W$ the mechanical work done on the surroundings; $M - W$ is the heat produced. Heat leaves by four routes:

- $R$, [radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md), infrared light exchanged with surrounding surfaces;
- $C$, [convection](../../thermodynamics/temperature-and-heat/convection.md), warm air or water carried away from the skin;
- $K$, [conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md) into solids touched;
- $E$, evaporation, which removes the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) of the water that leaves skin and airways.

The first three, the "dry" routes, depend on a temperature difference. If the surroundings are warmer than the skin they reverse and heat the body. Evaporation does not need that difference, only air that is not saturated with water. *In surroundings hotter than the skin it is the only way to lose heat.*

If $m$ is the mass and $c$ the average specific heat, about $3.5\unit{kJ/(kg\,K)}$, the mean body temperature changes at the rate

$$
\frac{\dd T}{\dd t} = \frac{S}{mc}.
$$

*Dimensions:* $\mathrm{W/(J/K)} = \mathrm{K/s}$. *Limit:* constant temperature means $S = 0$, not that no heat flows.

## The control loop

**Sensors.** Nerve endings in the skin report warmth and cold at the surface; others lie in the spinal cord, the abdomen and the brain. Skin sensors give early warning, so the response can begin before the core has changed.

**Integrator.** The signals converge on the **preoptic area** of the hypothalamus, which contains neurons that fire faster when warmed. The "set point" is not a number stored somewhere. It is the temperature at which the drives for warming and cooling balance.

**Effectors.** Four matter most, along with behaviour (clothing, shade, moving about), which is often the most powerful of all.

1. *Skin blood vessels.* Blood carries heat from the core to the surface. In the cold, sympathetic nerves constrict skin vessels, and the outer tissue acts as insulation. In the heat the constriction is released, and a separate, active widening accounts for some 80 to 90 % of the rise in flow. Total skin flow can reach 6 to 8 litres per minute in severe heat stress, more than the whole output of the heart at rest. The heart pumps more, and vessels to the gut constrict.
2. *Sweat glands.* Two to four million eccrine glands secrete a dilute salt solution. They are driven by sympathetic nerves which, unusually, release acetylcholine.
3. *Shivering.* Muscles contract rhythmically and against one another. Almost no external work is done, so nearly all the energy becomes heat.
4. *Brown fat.* Its mitochondria contain **uncoupling protein 1**, which lets protons return across the inner membrane without making ATP, so the energy of the fuel appears directly as heat. This *non-shivering thermogenesis* is important in newborn babies. In adults exposed to cold, shivering is usually the larger source, and the share of brown fat varies widely between people.

## Three zones: a simple model

Take a person at rest producing $M = 100\unit{W}$, and lump all dry routes into one **thermal conductance** $h$, in watts per kelvin, between the core at $T_\text{c} = 37\unit{^\circ C}$ and the surroundings at $T_\text{a}$:

$$
Q_\text{dry} = h\,(T_\text{c} - T_\text{a}).
$$

Changing skin blood flow changes $h$, but only between limits. Let these be $h_\text{min} = 5\unit{W/K}$ and $h_\text{max} = 14.3\unit{W/K}$, illustrative values for a lightly clothed person. Balance without sweating or shivering requires $h = M/(T_\text{c} - T_\text{a})$, which is possible only between

$$
T_\text{low} = T_\text{c} - \frac{M}{h_\text{min}} = 37 - 20 = 17\unit{^\circ C}
\quad\text{and}\quad
T_\text{high} = T_\text{c} - \frac{M}{h_\text{max}} = 37 - 7 = 30\unit{^\circ C}.
$$

In this **thermoneutral zone** blood flow alone is enough. Below it the body must make extra heat, $M = h_\text{min}(T_\text{c} - T_\text{a})$. Above it sweat must remove the rest, $E = M - h_\text{max}(T_\text{c} - T_\text{a})$. At $T_\text{a} = 37\unit{^\circ C}$ the dry loss is zero and evaporation carries everything. Better insulation lowers $h$ and moves both limits down, which is what clothing does.

![Left, the control loop: skin and deep temperature sensors signal the preoptic hypothalamus, which drives skin vessels, sweat glands, shivering muscle and brown fat; these change heat loss and heat production and so return the core temperature towards its set level. Right, computed heat flows of the simple model against surrounding temperature: heat production rises in the cold zone below 17 degrees, is constant at 100 watts above it, evaporation rises above 30 degrees, and dry heat loss becomes negative above 37 degrees](../../../figures/physiology/homeostasis/heat-balance-zones.svg)

## Worked example: exercise in warm air

A $70\unit{kg}$ person cycles with a metabolic rate of $800\unit{W}$, of which $20\,\%$ becomes external work. The heat produced is $M - W = 640\unit{W}$. Suppose dry losses take $100\unit{W}$. To keep $S = 0$, evaporation must remove $E = 540\unit{W}$.

Evaporating one gram of sweat takes about $2430\unit{J}$, so the necessary rate is

$$
\frac{540\unit{J/s}\times 3600\unit{s/h}}{2430\unit{J/g}} = 800\unit{g/h},
$$

or $0.8$ litres per hour, provided every drop evaporates. Without evaporation the temperature would rise by

$$
\frac{540\unit{W}}{(70\unit{kg})(3500\unit{J/(kg\,K)})} = 2.2\times10^{-3}\unit{K/s} \approx 8\unit{K/h},
$$

which would be dangerous well within the hour. *Check on the other side:* sweat that drips off cools almost nothing. In humid air, more must be secreted for the same cooling, and beyond some humidity no amount suffices. The loss also has a price: dehydration raises the concentration of the blood, which reduces the drive to sweat.

## When regulation shifts or fails

**Fever is not a failure of the thermostat but a change of its setting.** During infection, prostaglandin E₂ acts on preoptic neurons and shifts the balance point upwards. The person feels cold, skin vessels constrict and shivering begins *although the core is already warm*, until the new level is reached. When it falls again, the person flushes and sweats.

In **hyperthermia** the setting is unchanged but heat arrives faster than it can leave, as in heavy exertion or a humid heatwave. The cooling effectors are already working at full strength. A **wet-bulb temperature** of $35\unit{^\circ C}$, at which evaporation from the skin can no longer remove enough heat, has been taken as the limit of survival for about six hours. Experiments on young, healthy people found that regulation began to fail at lower values, around $31\unit{^\circ C}$ in humid conditions.

The ability to regulate also differs between people: babies lose heat quickly because they have a large surface for their mass, and older people generally respond less strongly to both heat and cold. Repeated exposure to heat improves it: sweating starts at a lower core temperature and increases more steeply.

## Common mistakes and limits

- **"Sweating cools you."** Evaporation does. Sweat that is wiped off or drips has done almost nothing.
- **"Flushed skin means a hot core."** It shows that the body is sending heat out. Pale, cold skin may cover a normal core.
- **"The core temperature is 37.0."** It is a range with a daily rhythm.
- **The model has one core and one conductance.** It also ignores the water that evaporates from skin and airways without sweating. Real bodies have gradients, heat also flows from skin to air through clothing and wind, and the limits $17$ and $30\unit{^\circ C}$ follow from the values chosen, not from measurement.

## Where this leads

*Energy balance and metabolic rate* explains where the heat comes from. The laws of the separate routes are in [heat transfer](../../thermodynamics/temperature-and-heat/heat-transfer.md).
