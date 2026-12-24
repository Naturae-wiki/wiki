---
id: fluid-dynamics/fluid-statics/pressure
title: "Pressure"
summary: "The normal force per unit area exerted by a fluid, acting equally in all directions at a point."
prerequisites: []
tags: [fluid-statics, pressure, fluids, pascal, isotropy]
aliases: [pressione]
references:
  - title: "Pressure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pressure"
    license: "CC-BY-SA-4.0"
    note: "Definition as normal force per area, scalar nature, pascal, standard atmosphere 101325 Pa, torr, gauge pressure, tyre example, molecular origin, negative pressure."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push a drawing pin into a board and the same force that does nothing through your thumb drives the point straight in. What changed is not the force but the area it is spread over. Pressure is the quantity that captures this: how much force acts on each square metre of a surface. For fluids, liquids and gases, it is more than a convenient ratio. A fluid at rest cannot hold a sideways (shear) force, so the only way it can push on anything is straight at it, and the push at any point has a single strength whatever the direction of the surface. That one number per point, the pressure, describes everything a resting fluid does to the walls that hold it and to the bodies immersed in it.

## Definition

Take a small flat surface of area $\Delta A$, placed anywhere in a fluid or against its wall, and let $\Delta F_\perp$ be the component of the fluid's force on it perpendicular to the surface. The pressure at that point is

$$
p = \lim_{\Delta A \to 0} \frac{\Delta F_\perp}{\Delta A}
$$

For a force spread evenly over a flat area $A$ this is simply $p = F_\perp/A$. Pressure is a **scalar**: it has a size but no direction of its own. The direction comes from the surface. On a small surface element of area $\dd A$ whose outward unit normal is $\vers n$, the force exerted by the fluid outside is

$$
\dd\vec F = -p\,\vers n\,\dd A
$$

The minus sign says that a fluid pushes **into** the surface, against its outward normal.

The SI unit is the **pascal**, $1\unit{Pa} = 1\unit{N/m^2} = 1\unit{kg\,m^{-1}\,s^{-2}}$. A pascal is small: a sheet of paper lying on a table presses down with roughly one pascal. Other units remain common: the bar ($1\unit{bar} = 10^5\unit{Pa}$), the standard atmosphere ($1\unit{atm} = 101\,325\unit{Pa}$), and the torr, defined as $1/760$ of an atmosphere and almost equal to one millimetre of mercury (about $133.3\unit{Pa}$), still used for blood pressure and vacuum work. Dimensionally, $[p] = [M][L]^{-1}[T]^{-2}$, the same as energy per unit volume, a fact that returns when pressure appears in energy balances for flowing fluids.

## Why pressure is the same in all directions

The claim that pressure at a point does not depend on the orientation of the surface needs proof, because for a solid it is false. A stretched rubber band pulls hard along its length and not at all across it.

Consider a tiny wedge of fluid at rest, drawn in the figure: a right-angled triangle in the $x$–$z$ plane with horizontal side $\dd x$, vertical side $\dd z$ and slanted side $\dd s$, extended a depth $\dd y$ out of the page. The slanted face makes an angle $\theta$ with the horizontal, so $\dd z = \dd s\,\sin\theta$ and $\dd x = \dd s\,\cos\theta$. Let $p_x$, $p_z$ and $p_s$ be the pressures on the vertical, bottom and slanted faces, $\rho$ the fluid's density and $g$ the gravitational acceleration.

![Left: a small body at rest in a fluid is pushed inward, along the normal, with the same pressure from every direction. Right: the wedge used to prove it; each surface force (per unit depth) is normal to its face, and the weight shrinks faster than they do.](../../../figures/fluid-dynamics/fluid-statics/pressure-isotropy.svg)

Because the fluid is at rest, it carries no shear, so each face feels only a normal force: $p_x\,\dd z\,\dd y$ pushing in the $+x$ direction on the vertical face, $p_z\,\dd x\,\dd y$ pushing up on the bottom face, and $p_s\,\dd s\,\dd y$ pushing inward on the slanted face. The inward normal of the slanted face has components $(-\sin\theta, -\cos\theta)$ in $(x, z)$. The weight is $\tfrac12\rho g\,\dd x\,\dd z\,\dd y$, downwards. By [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md), a body at rest has zero net force.

Horizontally:

$$
p_x\,\dd z\,\dd y - p_s\,\dd s\,\dd y\,\sin\theta = 0
\quad\Rightarrow\quad p_x\,\dd z = p_s\,\dd z
\quad\Rightarrow\quad p_x = p_s
$$

Vertically:

$$
p_z\,\dd x\,\dd y - p_s\,\dd s\,\dd y\,\cos\theta - \tfrac12\rho g\,\dd x\,\dd z\,\dd y = 0
\quad\Rightarrow\quad p_z = p_s + \tfrac12\rho g\,\dd z
$$

Now shrink the wedge to a point, $\dd z \to 0$. The surface forces scale like areas, the weight like a volume, so the weight term dies away and $p_z = p_s$. Since $\theta$ was arbitrary, $p_x = p_z = p_s$ for every orientation: **pressure at a point in a fluid at rest is the same in all directions**. The argument survives if the fluid accelerates as a whole, because the mass times acceleration is also proportional to the volume and vanishes in the same limit.

## Where pressure comes from

In a gas, pressure is the average effect of molecules hitting a surface. Each collision reverses part of a molecule's momentum, and the wall must supply that change; summed over the enormous number of impacts per second, the result is a steady force per unit area. The page on [pressure from molecular motion](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md) works this out for an ideal gas. In a liquid, the molecules are packed close and pressure is mainly the result of their repulsion when squeezed. Either way, random molecular motion has no preferred direction, which is the microscopic reason for the isotropy proved above.

## Worked examples

**Heel and elephant.** A person of mass $60\unit{kg}$ puts their whole weight for a moment on one stiletto heel of area $1.0\unit{cm^2} = 1.0\times10^{-4}\unit{m^2}$:

$$
p = \frac{mg}{A} = \frac{60\unit{kg}\times9.81\unit{m/s^2}}{1.0\times10^{-4}\unit{m^2}} \approx 5.9\times10^{6}\unit{Pa}
$$

An elephant of mass $4000\unit{kg}$ standing on four feet of roughly $0.12\unit{m^2}$ each gives $p = 4000\times9.81/(4\times0.12) \approx 8.2\times10^{4}\unit{Pa}$. The heel presses about seventy times harder on the floor, which is why it dents wooden boards that an elephant would not.

**The weight of the air.** A table top of $1.0\unit{m^2}$ carries the atmosphere's push of $101\,325\unit{N}$, about the weight of ten tonnes. It is not crushed because air at the same pressure pushes up on its underside, and the table only has to bear the small difference.

**Gauge and absolute pressure.** A tyre gauge reads $2.2\unit{bar}$. Gauges measure **gauge pressure**, the excess over the surrounding air, so the **absolute** pressure inside is $2.2 + 1.0 = 3.2\unit{bar} = 3.2\times10^5\unit{Pa}$. A flat tyre reads zero on the gauge, but its inside is still at one atmosphere.

## Checks

The units of the definition check out: $\mathrm{N/m^2} = \mathrm{kg\,m\,s^{-2}}/\mathrm{m^2} = \mathrm{kg\,m^{-1}\,s^{-2}}$. Multiplying by an area gives back newtons, as it must.

The isotropy result has two limits worth seeing. If the wedge is not shrunk, the vertical balance gives $p_z - p_s = \tfrac12\rho g\,\dd z$, so pressure is not uniform over finite distances: it grows with depth. That is the starting point of *hydrostatic pressure and Stevin's law*. And if the fluid is moving with internal friction, as in a viscous flow, the faces also carry shear forces and the normal forces on differently oriented faces can differ slightly; pressure is then defined as the average normal stress.

## Common mistakes

- **Treating pressure as a vector.** It has no direction; the force it produces on a surface does, and that direction is set by the surface's normal.
- **Confusing pressure with force.** A large force on a large area can be a small pressure. Snowshoes and wide tyres work by spreading the force, not by reducing it.
- **Mixing gauge and absolute pressure.** Formulas such as the ideal gas law need absolute pressure. Using a gauge reading there gives wrong answers, and a gauge reading of zero does not mean an empty container.
- **Thinking pressure only pushes down.** At a given point the push is the same up, down and sideways; this is why a submerged box feels pressure on all its faces.
- **Assuming pressure can never be negative.** Absolute pressure in a gas cannot fall below zero, but liquids can sustain tension, a negative absolute pressure, in a metastable state, as in the water columns of tall trees.

## Connections

This page has no prerequisites beyond the idea of force; it uses [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md) for the equilibrium of the wedge and links to the molecular picture in kinetic theory. Several pages build on it: *hydrostatic pressure and Stevin's law* follows how pressure grows with depth in a liquid at rest, *surface tension* explains the pressure jump across a curved liquid surface, and the *continuity equation* and Bernoulli's equation bring pressure into moving fluids.
