---
id: meteorology/weather-systems/thunderstorms
title: "Thunderstorms"
summary: "Single-cell, multicell and supercell storms, their life cycle, downdrafts and gust fronts, and the role of wind shear."
prerequisites: [meteorology/clouds-and-precipitation/atmospheric-stability-and-convection]
tags: [thunderstorm, convection, cumulonimbus, downdraft, wind-shear]
aliases: ["temporali", "cella temporalesca", "fronte di raffica"]
references:
  - title: "Thunderstorm"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Thunderstorm
    license: CC-BY-SA-4.0
    note: "Checked: three stages, 20-30 minute single cells, shear above 25 knots in the lowest 6 km for organised storms, storm motion, severe criteria, 5e8 kg of vapour and 1e15 J."
  - title: "Downburst"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Downburst
    license: CC-BY-SA-4.0
    note: "Checked: buoyancy and water loading terms, 1 g/kg equal to about 0.3 K, downdraught speed from negative energy, 4 km limit of microbursts, dry and wet types."
  - title: "Convective available potential energy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Convective_available_potential_energy
    license: CC-BY-SA-4.0
    note: "Checked: definition, maximum updraught speed, reasons why it is not reached, values of 1000 and 2500 J/kg as small and large, convective inhibition."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A thunderstorm is a machine that turns moist, warm air near the ground into rain, wind and electricity within an hour or so. Its working part is the **cell**: one strong updraught and the downdraught that the updraught's own rain creates. In still surroundings the two get in each other's way, and the cell kills itself in about half an hour. If the wind changes with height, updraught and downdraught can stand side by side, and the storm may live for hours. Much of the difference between a brief summer shower and a destructive supercell lies in that arrangement. By definition a thunderstorm has lightning and thunder; how they arise is the subject of [another page](lightning-and-thunder.md).

## Three ingredients and one energy

A storm needs moisture, an unstable atmosphere and something that lifts the first air: ground heated by the sun, a slope, a [front](fronts.md), or the outflow of an earlier storm. The page on [stability and convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md) explains why lifting is needed at all. A parcel that is not yet saturated is often colder than its surroundings at first. Only above the *level of free convection*, at height $z_f$, is it warmer, and it stays warmer up to the *equilibrium level* $z_n$. The work done by buoyancy between the two, per kilogram of air, is the **convective available potential energy**

$$
\mathrm{CAPE} = \int_{z_f}^{z_n} g\,\frac{T_p - T_e}{T_e}\,\dd z ,
$$

where $g$ is the acceleration of gravity, and $T_p$ and $T_e$ are the absolute temperatures of parcel and environment (strictly, virtual temperatures, which allow for the lightness of vapour). The energy needed to push the parcel up to $z_f$ is the *convective inhibition*. A layer with strong inhibition is called a cap, and it can prevent storms on a day with plenty of CAPE.

If all of CAPE became kinetic energy, then $\tfrac12 w^2 = \mathrm{CAPE}$ and the updraught would reach

$$
w_\text{max} = \sqrt{2\,\mathrm{CAPE}} .
$$

For $1000\unit{J/kg}$, a modest value for severe weather, this is $45\unit{m/s}$. For $2500\unit{J/kg}$, a large one, it is $71\unit{m/s}$. Real updraughts are normally slower, because the parcel mixes with drier air, carries the weight of its water and must push other air aside.

## The life of a single cell

**Developing stage.** The updraught fills the whole cloud, a growing tower of cumulus. Condensation releases latent heat, which keeps the parcel warmer than its surroundings.

**Mature stage.** The rising air reaches a layer where it is no longer buoyant, often the tropopause, and spreads sideways into an *anvil*. Meanwhile drops and ice particles have [grown large enough to fall](../clouds-and-precipitation/precipitation-processes.md). They drag air down and cool it by evaporating and melting. Updraught and downdraught now exist together. The heaviest rain, hail and strongest turbulence belong to this stage.

**Dissipating stage.** The rain falls through the updraught, and the cold air below spreads out under the cloud in all directions. It cuts off the supply of warm air. Only a weakening downdraught and the icy anvil remain.

A single cell without wind shear normally lasts 20 to 30 minutes in all.

![Sketch of a thunderstorm cell, not a measured section. Solid arrows are warm updraughts, dashed arrows cold downdraughts and outflow, dotted lines rain. In the first three panels the wind does not change with height and the rain ends the updraught. In the fourth the wind strengthens with height, the updraught leans, and the rain falls beside it](../../../figures/meteorology/weather-systems/thunderstorm-life-cycle.svg)

## Downdraughts and gust fronts

The downward push on a parcel has two parts, buoyancy and the load of water it carries:

$$
\frac{\dd w}{\dd t} \approx g\,\frac{T_p - T_e}{T_e} - g\,\ell ,
$$

where $w$ is positive upwards and $\ell$ is the mass of liquid water and ice per kilogram of air. One gram per kilogram weighs as much as a temperature deficit of about $0.3\unit{K}$, whereas evaporating that same gram cools the air by about $2.5\unit{K}$. Cooling is therefore usually the larger term, and dry air below the cloud favours it, because more rain evaporates.

**Worked example.** Air stays $4\unit{K}$ colder than surroundings at $290\unit{K}$ while it descends $2.5\unit{km}$. Its acceleration is $9.81\times4/290 = 0.135\unit{m/s^2}$. The energy gained is $0.135\times2500 = 338\unit{J/kg}$, and the speed is $\sqrt{2\times338} = 26\unit{m/s}$. At the ground the air must turn sideways. A strong, concentrated outflow of this kind is a **downburst**, called a *microburst* if it is no more than $4\unit{km}$ across. The gusts are of the same order as the downdraught speed.

The spreading pool of cold air has a sharp leading edge, the **gust front**. Let the pool have depth $h$ and be colder than the air around it by $\Delta T$. Its extra weight raises the surface pressure by $\Delta p = \rho g h\,\Delta T/T$, with $\rho$ the air density. Seen by an observer moving with the front, warm air approaches at speed $U$ and is brought to rest at the nose, where [Bernoulli's equation](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) gives $\Delta p = \tfrac12\rho U^2$. Hence

$$
U = \sqrt{2gh\,\frac{\Delta T}{T}} .
$$

With $h = 1\unit{km}$, $\Delta T = 5\unit{K}$ and $T = 295\unit{K}$, $\Delta p = 1.9\unit{hPa}$ and $U = 18\unit{m/s}$. This neglects friction and mixing, so real fronts tend to be slower. A barometer and a thermometer record the passage: pressure jumps up, temperature drops and the wind shifts and strengthens within minutes, often before the first rain. The front also lifts warm air over its nose and can start a new cell.

## Wind shear and the types of storm

**Vertical wind shear** is the change of the wind vector with height. A common measure is the difference between the winds at $6\unit{km}$ and near the ground. Organised storms usually need more than about $13\unit{m/s}$ (25 knots).

- **Single cell.** Shear is weak and the cell follows the cycle above. Severe weather is rare and brief.
- **Multicell cluster.** This is the most common form. Each cell lives about 20 minutes, but gust fronts keep starting new ones, and the cluster lasts for hours. If new cells repeatedly form on the upwind side, the storm seems to stand still and one valley receives all the rain. This is a frequent cause of flash floods. Cells arranged in a line form a squall line, treated under [mesoscale convective systems](mesoscale-convective-systems.md).
- **Supercell.** Shear is strong, and there is one large, rotating updraught, nearly steady for hours. Shear makes the air spin about a horizontal axis, like a rolling pin; the updraught tilts that axis upright. The [supercell page](supercells-and-tornadoes.md) follows this rotation down to the tornado.

Shear alone is not enough. When CAPE is small, strong shear may tear young clouds apart. The boundaries between types are gradual, and one storm can change type during its life.

## How large is the machine?

A typical storm is said to condense about $5\times10^8\unit{kg}$ of vapour. With a latent heat of $2.5\times10^6\unit{J/kg}$ this releases $1.3\times10^{15}\unit{J}$, an average of $7\times10^{11}\unit{W}$ over half an hour. Spread over $100\unit{km^2}$ the water would be a layer $5\unit{mm}$ deep.

How much becomes motion? Suppose each kilogram of rising air condenses $12\unit{g}$ of water. The storm then processes $4\times10^{10}\unit{kg}$ of air, and a CAPE of $1000\unit{J/kg}$ makes at most $4\times10^{13}\unit{J}$ of kinetic energy, about $3\%$ of the latent heat. Most of the rest warms the upper troposphere or offsets the cooling of rising air.

## Observation, limits and common mistakes

[Weather radar](../observation-and-forecasting/weather-radar.md) shows rain and hail; its Doppler signal reveals outflow and rotation. Radiosondes supply the profiles for CAPE and shear, satellites see anvils, and lightning networks locate the electrical activity.

- **"High CAPE means storms."** It means that storms would be strong *if* air were lifted through the cap.
- **"The downdraught is just falling rain."** It is air, pulled down by the weight of water and even more by cooling.
- **"Straight-line damage must be from a tornado."** Outflow winds diverge from a point, whereas tornado debris converges and turns.
- **Trusting parcel theory to a metre per second.** It leaves out mixing and pressure forces, which matter most in sheared storms.

## Connections

The page builds on [stability and convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md) and on [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md). Clusters of thunderstorms over warm seas are the raw material of [tropical cyclones](tropical-cyclones.md), and gust fronts and microbursts are central to [aviation meteorology](../applied-meteorology/aviation-meteorology.md).
