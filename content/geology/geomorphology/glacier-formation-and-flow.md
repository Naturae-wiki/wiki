---
id: geology/geomorphology/glacier-formation-and-flow
title: "Glacier formation and flow"
summary: "Snow to ice, accumulation and ablation, glacier types, and flow by internal creep under Glen's law and basal sliding."
prerequisites: [fluid-dynamics/complex-fluids-and-microfluidics/non-newtonian-fluids, materials-engineering/mechanical-behaviour/creep-of-materials]
tags: [glaciers, ice, glen-flow-law, mass-balance, geomorphology]
aliases: ["ghiacciai", "formazione e movimento dei ghiacciai", "legge di Glen"]
references:
  - title: "Glacier"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Glacier
    license: CC-BY-SA-4.0
    note: "Checked: snow to firn to ice, zones, thermal types, Glen exponent 2 to 4, driving stress, basal sliding, speeds of 1 and 20 to 30 m per day, surges, 50,000 km2 limit, Forbes in the 1840s."
  - title: "Glacier mass balance"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Glacier_mass_balance
    license: CC-BY-SA-4.0
    note: "Checked: accumulation and ablation processes, water-equivalent units, balance year, equilibrium line, stakes and snow pits, geodetic and gravimetric methods."
  - title: "Ice sheet"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ice_sheet
    license: CC-BY-SA-4.0
    note: "Checked: areas and mean thickness of the Greenland and Antarctic ice sheets, ice streams, and the aircraft lost in 1942 and found under 81 m of ice 50 years later."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A glacier is a slow conveyor of ice. Snow piles up on its high, cold part, turns to ice under its own weight, creeps downhill and disappears at the lower end by melting or by breaking off into water. The ice is solid, yet over years it flows like a very stiff liquid. The front of a glacier can stand still for decades while the ice behind it keeps moving.

## From snow to ice

Fresh snow is mostly air. Where some of each winter's snow survives the summer, new layers bury the old ones. The crystals lose their delicate points, pack together and grow into rounded grains, and meltwater that refreezes helps to cement them. This old granular snow is called **firn**. Under further load the grains weld and the remaining air is closed off in bubbles. The material is now **glacier ice**, with a density close to $917\unit{kg/m^3}$, the value for bubble-free ice.

The change can be followed as a loss of air. A snow layer of density $300\unit{kg/m^3}$ contains $1 - 300/917 = 67\%$ air by volume. At about $830\unit{kg/m^3}$, where the pores typically become isolated, the share is $9.5\%$. In a temperate glacier, helped by meltwater, the change takes years. In the cold, dry centre of an ice sheet it takes much longer.

Burial can be fast. An aircraft that came down on the Greenland ice sheet in 1942 was recovered 50 years later from beneath $81\unit{m}$ of ice, an average of $1.6\unit{m}$ per year.

## Gain, loss and the equilibrium line

**Accumulation** is every process that adds mass: snowfall first of all, but also avalanches, wind-blown snow and freezing water. **Ablation** is every process that removes it: melting, sublimation, wind erosion and the **calving** of icebergs. Both are expressed in metres of *water equivalent*, the depth of water the gained or lost ice would give. The **specific mass balance** $b$ is accumulation minus ablation at one place over a year.

On most mountain glaciers $b$ is positive in the upper part, the **accumulation zone**, and negative in the lower part, the **ablation zone**. They meet at the **equilibrium line**, where $b = 0$. The accumulation zone usually covers 60 to 70% of the area. If $b$ summed over the glacier is negative for many years, the glacier thins and its front retreats. This removes the lowest and warmest ice, so a new balance may be reached at a smaller size. If even the top loses ice, no such balance exists in that climate and the glacier will vanish.

A steady glacier must therefore carry the surplus of the upper zone through the section below the equilibrium line. In the accumulation zone ice moves slightly downwards relative to the surface, and in the ablation zone it comes up to it.

![Left: sketch of a glacier in section, not to scale. Arrows show gain and loss at the surface and thin lines show paths of ice, which sinks above the equilibrium line and emerges below it. Right: speed against height for the slab of the worked example, with 3.9 metres per year of sliding at the bed. With the exponent 3, shear is concentrated near the bed, much more than in a Newtonian fluid with the same surface speed](../../../figures/geology/geomorphology/glacier-balance-and-velocity.svg)

## Why solid ice flows: Glen's law

Glacier ice is a crystalline solid very close to its melting point, so it deforms by [creep](../../materials-engineering/mechanical-behaviour/creep-of-materials.md), as hot metals do. In simple shear, with shear stress $\tau$ and shear rate $\dot\gamma = \dd u/\dd z$, laboratory and field data follow **Glen's flow law**

$$
\dot\gamma = 2A\,\tau^{\,n},\qquad n \approx 3,
$$

where $A$ increases strongly with temperature and reported values of $n$ lie between 2 and 4. For ice at the melting point $A \approx 2.4\times10^{-24}\unit{Pa^{-3}\,s^{-1}}$. At $-10\unit{^\circ C}$ it is about seven times smaller. The factor 2 is a convention that comes from defining the strain rate as half of $\dot\gamma$. In the language of [non-Newtonian fluids](../../fluid-dynamics/complex-fluids-and-microfluidics/non-newtonian-fluids.md) ice is shear-thinning: its apparent viscosity $\tau/\dot\gamma = 1/(2A\tau^2)$ falls when the stress rises.

**A slab on a slope.** Take ice of thickness $H$ and density $\rho$ on a bed of slope $\alpha$. The weight component along the slope of the ice above height $z$ is held by the shear stress there, so

$$
\tau(z) = \rho g(H - z)\sin\alpha .
$$

At the bed this is the **driving stress** $\rho gH\sin\alpha$. Insert it in Glen's law and integrate from the bed, where the ice slides at speed $u_b$:

$$
u(z) = u_b + \frac{2A(\rho g\sin\alpha)^n}{n+1}\left[H^{n+1} - (H-z)^{n+1}\right].
$$

At the surface the creep part is $\frac{2A}{n+1}\tau_b^{\,n}H$, with $\tau_b$ the stress at the bed. With $n = 3$ it grows as $H^4$: doubling the thickness makes creep 16 times faster. At half height the ice already has $1 - (1/2)^4 = 94\%$ of the creep speed of the surface. The mean over the thickness is $(n+1)/(n+2) = 0.8$ of the surface value.

The top few tens of metres are under little stress and are brittle. Where the speed changes along or across the glacier they crack into **crevasses**, which are seldom much deeper than about $50\unit{m}$ because creep closes them below.

## Sliding on the bed

A glacier frozen to its bed moves only by internal creep, or by shearing the sediment below. If the bed is at the melting point, a film of water forms and the ice slides. Three things favour melting there:

- **Pressure** lowers the melting point. The [Clausius-Clapeyron relation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) gives $0.074\unit{K}$ per $\mathrm{MPa}$ for pure ice, so $1.3\unit{K}$ under $2000\unit{m}$ of ice.
- **Heat from the Earth.** A flow of $0.06\unit{W/m^2}$ melts about $6\unit{mm}$ of ice per year if none of it escapes upwards.
- **Friction** of the sliding itself, a positive feedback.

Water under high pressure also carries part of the weight of the ice and so reduces friction. Changes in this drainage are a leading explanation of **surges**, short periods in which a glacier may move at up to about $90\unit{m}$ per day before returning to its usual pace. Their cause is not settled, and one explanation may not fit every glacier.

## Worked example

A temperate valley glacier has $H = 200\unit{m}$, a slope of $5^\circ$ and $\rho = 917\unit{kg/m^3}$. The stress at the bed is $917\times9.81\times200\times\sin5^\circ = 1.57\times10^5\unit{Pa}$. The creep speed at the surface is

$$
\tfrac12\,(2.4\times10^{-24})(1.57\times10^5)^3(200) = 9.3\times10^{-7}\unit{m/s} \approx 29\unit{m/yr},
$$

or $8\unit{cm}$ per day, with a mean over depth of $23.4\unit{m/yr}$.

Is this enough to carry the supply? Let the accumulation zone be $5\unit{km}$ long, as wide as the glacier, with a mean balance of $+1\unit{m}$ of water per year, that is $1.09\unit{m}$ of ice. The flux through the equilibrium line is $5000\times1.09 = 5450\unit{m^2/yr}$ per metre of width, which needs a mean speed of $5450/200 = 27.3\unit{m/yr}$. Creep gives $23.4$, so in a steady state the remaining $3.9\unit{m/yr}$ must be sliding.

**Check.** Creep flux scales as $H^5$. A supply 10% larger could be carried by ice only 2% thicker.

Many glaciers move faster than this, around a metre per day, and the fast outlets of Greenland reach $20$ to $30\unit{m}$ per day. Such speeds need rapid sliding or a deforming bed as well as creep.

## Kinds of glacier

By shape, **valley glaciers** are confined by rock walls, **ice caps** cover high ground, and **ice sheets** exceed $50\,000\unit{km^2}$. Two ice sheets exist today: Greenland, with $1.7$ million $\mathrm{km^2}$, and Antarctica, with about $14$ million, both around $2\unit{km}$ thick on average. They drain largely through fast **ice streams**. By temperature, a **temperate** glacier is at the melting point throughout, a **polar** one is below it down to the bed, and many are mixed (*polythermal*).

## How it is measured

Stakes drilled into the ice show how much surface melts, and pits or probes give the depth and density of the winter snow. Repeated satellite positions of markers give the surface speed. Repeated elevation surveys give changes of volume, and satellite [gravimetry](../../geophysics/solid-earth/gravimetry.md) the mass lost by whole regions, though not by single small glaciers. James Forbes gave the essentially correct explanation of ice flow in the 1840s, but it took decades to be accepted.

## Common mistakes and limits

- **"A retreating glacier flows backwards."** The ice still moves downhill. The front retreats because ablation there exceeds the supply.
- **Treating ice as Newtonian.** When the stress doubles, the shear rate grows eightfold.
- **Trusting the slab too far.** It ignores valley walls, stretching along the flow and temperature changes with depth. $A$ is uncertain, and water or dust in the ice changes it.

## Connections

What moving ice does to rock is the subject of [glacial erosion and landforms](glacial-landforms.md). Frozen ground without glaciers is treated in [periglacial processes](periglacial-processes-and-permafrost.md). The response of today's glaciers to warming is followed in [glaciers in a changing climate](../../climate-science/carbon-ocean-and-cryosphere/glaciers-in-a-changing-climate.md), and larger bodies in [ice-sheet dynamics](../../climate-science/carbon-ocean-and-cryosphere/ice-sheet-dynamics.md).
