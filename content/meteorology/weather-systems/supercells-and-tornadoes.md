---
id: meteorology/weather-systems/supercells-and-tornadoes
title: "Supercells and tornadoes"
summary: "Rotating thunderstorms, mesocyclones, how tornadoes form, the Enhanced Fujita scale and tornado warnings."
prerequisites: [meteorology/weather-systems/thunderstorms, meteorology/winds/gradient-and-cyclostrophic-wind]
tags: [meteorology, supercell, tornado, mesocyclone, vorticity]
aliases: ["supercelle e tornado", "mesociclone", "trombe d'aria"]
references:
  - title: "Supercell"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Supercell
    license: CC-BY-SA-4.0
    note: "Checked: definition, lifetime, tilting of horizontal vorticity, storm splitting, downdraughts, radar features, share producing tornadoes."
  - title: "Tornado"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tornado
    license: CC-BY-SA-4.0
    note: "Checked: definition, typical and extreme sizes and winds, sense of rotation, wall clouds, radar and spotters, records, myths."
  - title: "Tornadogenesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tornadogenesis
    license: CC-BY-SA-4.0
    note: "Checked: role and temperature of the rear flank downdraught, storm-relative helicity, evidence for bottom-up formation, landspouts."
  - title: "Enhanced Fujita scale"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Enhanced_Fujita_scale
    license: CC-BY-SA-4.0
    note: "Checked: wind ranges, shares by rating, 3-second gusts, 28 damage indicators, start of use on 1 February 2007."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Roll a pencil between your palms and it spins about a horizontal axis. Tip one end up and it spins about a vertical one. A **supercell** gets its rotation in this way. Wind that changes with height makes the air roll, and a powerful updraught tips the roll upright. A **tornado** needs one more step, the one a skater uses when pulling in the arms: air that turns slowly over a wide circle is drawn into a narrow one and speeds up. The first step is well understood. The second, near the ground, is still an active research question.

## The rotating storm

A supercell is a [thunderstorm](thunderstorms.md) with a **mesocyclone**: a deep, persistently rotating updraught, commonly 2 to $10\unit{km}$ across. It is the rarest of the main storm types and potentially the most severe. It typically lasts 2 to 4 hours, sometimes much longer, because its rain falls beside the updraught instead of into it.

Seen from above in the Northern Hemisphere, its main parts are:

- the **updraught**, with a rain-free base below; a lowered, sometimes rotating *wall cloud* may hang from it;
- the **forward flank downdraught**, with the main rain and hail;
- the **rear flank downdraught**, which descends and wraps around the back of the updraught. Rain carried round with it draws the **hook echo** on radar.

![Left: plan-view sketch of a supercell in the Northern Hemisphere; the shaded area is rain and the triangle marks where a tornado is most likely. Right: computed wind speed (solid) and pressure deficit (dashed) in an ideal vortex with greatest wind 67 m/s at 75 m from the axis](../../../figures/meteorology/weather-systems/supercell-plan-and-vortex-profile.svg)

## Where the rotation comes from

Rotation is measured by [vorticity](../../fluid-dynamics/ideal-fluids/vorticity.md), twice the local rate of turning. If the wind $u$ increases with height at a rate $S = \partial u/\partial z$, the air has horizontal vorticity $S$, even when every streamline is straight. Let $x$ point along the shear, $y$ to its left and $z$ up. An updraught $w(y)$ lifts some of these horizontal vortex tubes more than others, and vertical vorticity $\zeta$ appears:

$$
\frac{\partial\zeta}{\partial t} \approx S\,\frac{\partial w}{\partial y}.
$$

**Example.** A wind change of $20\unit{m/s}$ over $6\unit{km}$ gives $S = 3.3\times10^{-3}\unit{s^{-1}}$. If $w$ varies by $20\unit{m/s}$ over $3\unit{km}$, then $\partial\zeta/\partial t = 2.2\times10^{-5}\unit{s^{-2}}$. After 10 minutes $\zeta \approx 1.3\times10^{-2}\unit{s^{-1}}$, about a hundred times the Coriolis parameter. This is the size found in mesocyclones, reached within the lifetime of one updraught.

The sign of $\partial w/\partial y$ differs on the two sides of the updraught. A tube lifted in the middle therefore gives a *pair* of vortices: counterclockwise on the right of the shear, clockwise on the left. The storm may split into a right-moving and a left-moving one. If, however, the wind also turns with height so that the inflow $\vec V - \vec C$ (wind relative to a storm moving at $\vec C$) runs *along* the horizontal vorticity $\vec\omega_h$, the air already corkscrews as it enters, and the whole updraught rotates one way. This is measured by the **storm-relative helicity** of the lowest layer of depth $h$:

$$
\mathrm{SRH} = \int_0^h (\vec V - \vec C)\cdot\vec\omega_h\,\dd z ,
$$

in $\unit{m^2/s^2}$. Inflow at $15\unit{m/s}$ along a vorticity of $10^{-2}\unit{s^{-1}}$ through $1\unit{km}$ gives $150\unit{m^2/s^2}$.

The updraught itself needs [instability](../clouds-and-precipitation/atmospheric-stability-and-convection.md). If all the available energy, say $2500\unit{J/kg}$, became motion, the speed would be $\sqrt{2\times2500} = 71\unit{m/s}$. Mixing and the weight of rain reduce this. Even so, some updraughts in tornadic storms exceed $240\unit{km/h}$ ($67\unit{m/s}$).

## From mesocyclone to tornado

A **tornado** is a violently rotating column of air in contact with both the ground and the base of a cumuliform cloud. Tilting by an updraught cannot easily explain it, because the tilted air is already rising *away* from the ground. In the usual account the rear flank downdraught solves this problem. It brings rotating air down to the surface, and the updraught then draws that air inwards and stretches it upwards.

With little friction, air keeps its angular momentum per unit mass, $rv$. Air circling at $5\unit{m/s}$ at a radius of $1\unit{km}$ and drawn in to $75\unit{m}$ would reach

$$
v = 5\unit{m/s}\times\frac{1000}{75} = 67\unit{m/s}.
$$

If the downdraught air is too cold, it is too heavy to be lifted again. Field studies find that tornadic supercells have a rear flank downdraught only a few kelvin cooler than the updraught. This is one reason why most supercells, 70% or more, never produce a tornado. Older descriptions have the vortex build down from the cloud. Observations now show that many form first near the ground, or at all low levels together. Which conditions decide the outcome is not settled.

**Pressure in the core.** In a tornado the Coriolis force is negligible and the pressure gradient supplies the centripetal acceleration ([cyclostrophic balance](../winds/gradient-and-cyclostrophic-wind.md)): $\dd p/\dd r = \rho v^2/r$. Take a *Rankine vortex*: $v = Vr/R$ inside the core radius $R$, and $v = VR/r$ outside. The outer part contributes a pressure drop $\frac12\rho V^2$ and the core another $\frac12\rho V^2$, so at the axis

$$
\Delta p = \rho V^2 .
$$

For $V = 67\unit{m/s}$ and $\rho = 1.1\unit{kg/m^3}$ this is $4.9\unit{kPa}$, or $49\unit{hPa}$. Air drawn into this low pressure expands, cools and condenses, which makes the funnel visible. Near the ground this happens on the axis if the drop equals the one met on rising to cloud base at height $z_b$, that is if $\rho V^2 \approx \rho g z_b$. For $V = 67\unit{m/s}$, $z_b$ is about $460\unit{m}$. With a higher or drier base the funnel stops short of the ground, yet the destructive wind may already be there. Dust at the surface is then the only visible sign.

Not all tornadoes need a supercell. **Landspouts** and fair-weather **waterspouts** form when a growing cloud stretches rotation already present along a line of converging wind. They are usually weaker.

## Measuring strength: the EF scale

Few instruments survive a direct hit, so tornadoes are rated by the damage they leave. The **Enhanced Fujita scale**, used in the United States since 1 February 2007, replaced Ted Fujita's scale of 1971. Surveyors compare 28 kinds of building, other structure and tree (*damage indicators*) with described degrees of damage. From these they estimate the 3-second gust:

| Rating | Gust (m/s) | Share of tornadoes |
|---|---|---|
| EF0 | 29 to 38 | 52.8% |
| EF1 | 38 to 49 | 33.0% |
| EF2 | 49 to 60 | 8.4% |
| EF3 | 61 to 74 | 2.2% |
| EF4 | 74 to 89 | 0.45% |
| EF5 | above 89 | 0.05% |

The other 3.1% could not be rated. The scale is an estimate, not a measurement. A violent tornado that crosses empty fields may get a low rating. Mobile Doppler radars have measured much stronger winds than the damage suggested in some cases. Their record is $135 \pm 9\unit{m/s}$, near Oklahoma City in 1999.

A typical tornado is about $80$ to $150\unit{m}$ across and travels a few kilometres. The extremes are far larger: $4.2\unit{km}$ wide at El Reno, Oklahoma, in 2013, and a path of $352\unit{km}$ in the Tri-State Tornado of 1925.

## Detection and warnings

A **watch** says that conditions favour tornadoes over a large area in the coming hours. A **warning** says that one has been seen or is indicated by radar, and that people should take shelter now. [Doppler radar](../observation-and-forecasting/weather-radar.md) shows a mesocyclone as strong winds towards and away from the radar side by side. A ball of strong echo in the hook can be debris already in the air.

Radar has a blind spot. Because the Earth curves away and the beam points slightly upwards, a beam raised by $0.5^\circ$ is about $2.9\unit{km}$ above the ground at a distance of $160\unit{km}$. It sees the mesocyclone but not the tornado. Trained spotters fill the gap. A persistent rotating wall cloud usually comes 5 to 30 minutes before the tornado. Since many supercells never produce one, some false alarms are the price of early warning.

## Common mistakes

- **"The Coriolis force makes tornadoes spin."** For $V = 67\unit{m/s}$, a width of $150\unit{m}$ and $f = 10^{-4}\unit{s^{-1}}$, the Rossby number $V/(fL)$ is about 4500. About 99% turn cyclonically because of the way shear is arranged in the storm's surroundings.
- **"The funnel is the tornado."** The tornado is the wind, which is wider than the funnel.
- **"Open the windows to equalise pressure."** Wind and debris do the damage, and open windows can make it worse.
- **"An overpass is a good shelter."** Wind speeds up beneath it. A basement or a small inner room on the lowest floor is far safer.
- **"Rivers, hills or cities give protection."** Tornadoes have crossed all of them.

## Connections

This page combines the storm structure of [thunderstorms](thunderstorms.md) with the stretching of vortex tubes in [Kelvin's and Helmholtz's theorems](../../fluid-dynamics/ideal-fluids/kelvin-and-helmholtz-theorems.md). Storms that line up instead of standing alone are treated in [mesoscale convective systems](mesoscale-convective-systems.md). [Tropical cyclones](tropical-cyclones.md) are also warm-cored vortices, but they are thousands of times wider and do feel the Earth's rotation.
