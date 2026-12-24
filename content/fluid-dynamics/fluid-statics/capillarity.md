---
id: fluid-dynamics/fluid-statics/capillarity
title: Capillarity
summary: "The rise or fall of a liquid in narrow tubes due to surface tension and wetting."
prerequisites: [fluid-dynamics/fluid-statics/surface-tension, fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [fluid-statics, capillarity, surface-tension, contact-angle, wetting]
aliases: [capillarità, legge di Jurin, "legge di Borelli-Jurin"]
references:
  - title: "Jurin's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Jurin's_law"
    license: "CC-BY-SA-4.0"
    note: "Checked the name of the law, that it covers both rise and fall in a thin tube, and that it is valid when the radius is smaller than the capillary length."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dip the corner of a paper towel in water and the water climbs into it, against gravity. Stand a thin glass tube in a dish of water and the water inside rises above the level outside; the thinner the tube, the higher it goes. Do the same with mercury and the level inside *falls*. No pump is at work. The liquid touches a solid, the contact bends its surface, and a bent surface carries a jump of pressure. Capillarity is what happens when that jump has to be balanced by the weight of a column of liquid.

## The idea in words

Two ideas are combined. First, a liquid meets a solid wall at a definite angle, which depends on how strongly the solid attracts the liquid. Water creeps up clean glass, so in a narrow tube its surface is hollow, like a cup. Second, across a curved surface under tension the pressure is lower on the outer, convex side. For a hollow water surface that side is the water. Just under the surface, the water in the tube is therefore at *less* than atmospheric pressure, while the water in the dish at the same level as the outside surface is at atmospheric pressure. The difference pushes water up the tube until the weight of the column makes up for it.

## The contact angle

Three interfaces meet along the line where the surface of the liquid touches the wall: liquid-gas, solid-gas and solid-liquid. Let $\gamma$, $\gamma_\text{SG}$ and $\gamma_\text{SL}$ be their energies per unit area, in $\mathrm{J/m^2} = \mathrm{N/m}$. The **contact angle** $\theta$ is measured *inside the liquid*, between the wall and the liquid surface.

Suppose that the contact line moves along a flat wall by a small distance $\dd s$, covering dry wall with liquid. For each unit length of the line, an area $\dd s$ of solid-gas interface is replaced by the same area of solid-liquid interface. The liquid-gas surface grows by $\dd s\,\cos\theta$, the projection of the shift on the direction of that surface. In equilibrium the energy does not change to first order:

$$
(\gamma_\text{SL} - \gamma_\text{SG})\,\dd s + \gamma\cos\theta\,\dd s = 0
\quad\Rightarrow\quad
\gamma\cos\theta = \gamma_\text{SG} - \gamma_\text{SL} .
$$

This is **Young's equation**, valid for a smooth, clean, uniform solid. If wetting the wall saves energy, $\gamma_\text{SG} > \gamma_\text{SL}$ and $\theta < 90^\circ$: the liquid *wets* the wall. If it costs energy, $\theta > 90^\circ$. Water on very clean glass has $\theta$ close to $0^\circ$, and mercury on glass about $140^\circ$. Real values depend a good deal on dirt and roughness. If $\gamma_\text{SG} - \gamma_\text{SL}$ exceeds $\gamma$, no angle satisfies the equation, and the liquid spreads into a film.

## Statement: Jurin's law

A tube of inner radius $r$ stands in a wide dish of liquid of density $\rho$. If $r$ is much smaller than the capillary length $\ell_c = \sqrt{\gamma/(\rho g)}$, the liquid in the tube stands higher than that in the dish by

$$
h = \frac{2\gamma\cos\theta}{\rho g r} .
$$

Here $\gamma$ is the [surface tension](surface-tension.md) in $\mathrm{N/m}$, $\rho$ is in $\mathrm{kg/m^3}$ (the much smaller density of the air is neglected), $g$ in $\mathrm{m/s^2}$, and $h$ and $r$ in metres. A negative $h$, for $\theta > 90^\circ$, means that the liquid stands lower.

![Left: the surface of a wetting liquid in a narrow tube, a spherical cap of radius R that meets the wall at the contact angle θ, measured in the liquid. The pressure just below it is lower than that of the air. Right: equilibrium levels in glass tubes, heights to scale and widths enlarged. Halving the radius doubles the rise of water; mercury is pushed down](../../../figures/fluid-dynamics/fluid-statics/capillary-rise-and-meniscus.svg)

## Derivation from the pressure

**Shape of the surface.** In a tube much narrower than $\ell_c$, the weight of the liquid changes the pressure very little over the height of the curved surface, the *meniscus*. The pressure jump is therefore nearly the same all over it, and so is the curvature: the meniscus is part of a sphere of radius $R$. In the left part of the figure, the radius drawn to the contact line is perpendicular to the surface, and makes the angle $\theta$ with the horizontal. So $r = R\cos\theta$.

**Pressure under the meniscus.** The air above is at $p_0$ and is on the inner side of the sphere. By the Young-Laplace equation the pressure in the liquid just below is

$$
p = p_0 - \frac{2\gamma}{R} = p_0 - \frac{2\gamma\cos\theta}{r} .
$$

**Hydrostatics.** Go down inside the tube by $h$, to the level of the liquid surface in the dish. By [Stevin's law](hydrostatic-pressure.md) the pressure there is $p + \rho gh$. At the same level in the dish, under a wide flat surface, it is $p_0$. The two points are connected through the same liquid at rest, so the pressures are equal:

$$
p_0 - \frac{2\gamma\cos\theta}{r} + \rho gh = p_0 ,
$$

and Jurin's law follows.

**The same result from forces.** The vertical pull on the liquid along the contact line, of length $2\pi r$, is $2\pi r\,\gamma\cos\theta$. The weight of the column is $\rho g\,\pi r^2h$, if we neglect the small volume of the meniscus. Setting them equal gives the same $h$. Use one argument or the other, not both: the pressure jump and the pull are two descriptions of one effect.

## Where the energy goes

Raising the column by $\dd h$ wets an area $2\pi r\,\dd h$ of wall and frees the energy $(\gamma_\text{SG} - \gamma_\text{SL})\,2\pi r\,\dd h = 2\pi r\gamma\cos\theta\,\dd h$. A column of height $x$ has its centre of mass at $x/2$, so its potential energy is $\rho g\,\pi r^2x\cdot x/2$. The total is

$$
E(x) = \tfrac12\pi r^2\rho g\,x^2 - 2\pi r\gamma\cos\theta\,x .
$$

Its minimum, $\pi r^2\rho g\,x = 2\pi r\gamma\cos\theta$, is Jurin's height once more. At $x = h$ the first term is exactly *half* the second. So only half of the energy released by wetting is stored as height. The other half is turned into heat by viscous friction, whatever the viscosity is. If the viscosity is low, the column can overshoot and swing about $h$ before it settles.

## Worked examples

**Water in a glass tube.** At $20\,^\circ\mathrm{C}$, $\gamma = 0.0728\unit{N/m}$ and $\rho = 998\unit{kg/m^3}$. With $\theta \approx 0$ and $r = 0.50\unit{mm}$,

$$
h = \frac{2\times0.0728}{998\times9.81\times0.50\times10^{-3}}\unit{m} = 0.0297\unit{m} \approx 3.0\unit{cm}.
$$

The pressure under the meniscus is $2\gamma/r = 291\unit{Pa}$ below atmospheric. The column weighs $2.29\times10^{-4}\unit{N}$, equal to the pull $2\pi r\gamma$. Since $\ell_c = 2.7\unit{mm}$, the condition $r \ll \ell_c$ is met.

**Mercury.** With $\gamma = 0.4865\unit{N/m}$, $\rho = 13\,546\unit{kg/m^3}$, $\theta = 140^\circ$ and the same tube, $\cos\theta = -0.766$ and $h = -11\unit{mm}$. A mercury barometer with a thin tube reads too low, which is why accurate ones use wide tubes.

**Between two plates.** For two vertical plates a distance $d$ apart the surface is part of a *cylinder* of radius $R = d/(2\cos\theta)$, and the jump is $\gamma/R$. So $h = 2\gamma\cos\theta/(\rho gd)$. A gap $d$ gives the same rise as a tube of *radius* $d$.

**Can capillarity lift sap to the top of a tree?** To hold up $100\unit{m}$ of water, a fully wetted tube would need $r = 2\gamma/(\rho gh) = 0.15\unit{\mu m}$. In a conduit of radius $20\unit{\mu m}$, a reasonable size for the vessels in wood, the rise is only $0.74\unit{m}$. The vessels themselves cannot do it. In the accepted explanation the menisci that hold the water are in the far finer pores of the leaves, and evaporation there pulls up a continuous column of water, which is under tension.

## Checks and limiting cases

- **Dimensions.** $\gamma/(\rho gr)$ is in $\mathrm{(N/m)/(N\,m^{-3}\cdot m) = m}$.
- **Neutral wetting.** For $\theta = 90^\circ$ the surface is flat and $h = 0$.
- **Wide tube.** The formula gives $h \to 0$ as $r \to \infty$. When $r$ is comparable with $\ell_c$ the meniscus is no longer spherical, and the formula fails before that. In a wide vessel the liquid only climbs a few millimetres along the wall.
- **Volume of the meniscus.** Here $h$ is the height of the lowest point of the meniscus. For $\theta = 0$, the liquid above that point is a cylinder of volume $\pi r^3$ less a half sphere, $\pi r^3 - \tfrac23\pi r^3 = \tfrac13\pi r^3$. Including its weight replaces $h$ by $h + r/3$. For $r = 0.5\unit{mm}$ this is a correction of $0.17\unit{mm}$ in $30$.
- **No gravity.** As $g \to 0$ the height grows without limit: a wetting liquid fills the whole tube.

## Common mistakes

- **Thinking that a short tube becomes a fountain.** If the tube ends below the height $h$, the liquid stops at the rim. There the surface flattens until its radius of curvature fits the smaller height, $2\gamma/R = \rho g h'$, with $h'$ the actual height. Otherwise we would have a machine of perpetual motion.
- **Placing the high pressure on the wrong side.** The pressure is lower on the *convex* side of the surface. In rising water that is the liquid.
- **Measuring the contact angle outside the liquid.** It is always taken inside.
- **Using the diameter in place of the radius.** The factor 2 in the formula goes with $r$.
- **Trusting one contact angle.** On real surfaces, the angle of an advancing liquid is larger than that of a receding one. Heights measured while the liquid rises and while it falls can differ.

## Connections

The law bears the name of James Jurin, who studied the effect in the eighteenth century. This page joins the two halves of fluid statics: [surface tension](surface-tension.md) supplies the pressure jump and the [hydrostatic law](hydrostatic-pressure.md) the weight that balances it. The energy argument is another case of [stable equilibrium](../../mechanics/work-and-energy/stability-of-equilibrium.md) as a minimum of energy. How *fast* a liquid rises depends on viscosity, through *Poiseuille flow*. Capillarity decides how soils and porous rocks hold water, and at the scale of *microfluidics* it often matters more than gravity.
