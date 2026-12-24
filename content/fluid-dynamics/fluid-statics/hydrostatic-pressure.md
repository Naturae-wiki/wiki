---
id: fluid-dynamics/fluid-statics/hydrostatic-pressure
title: "Hydrostatic pressure and Stevin's law"
summary: "In a fluid at rest, pressure increases linearly with depth in proportion to density and gravity."
prerequisites: [fluid-dynamics/fluid-statics/pressure]
tags: [fluid-statics, pressure, hydrostatics, gravity, barometer]
aliases: [legge di Stevino, pressione idrostatica]
references:
  - title: Hydrostatic pressure
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hydrostatic_pressure
    license: CC-BY-SA-4.0
    note: Checked the assumptions behind Stevin's law (constant density and gravity), the pressure gradient as body force density, and the exponential law for an isothermal gas.
  - title: Vertical pressure variation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vertical_pressure_variation
    license: CC-BY-SA-4.0
    note: Checked the hydrostatic paradox and Stevin's explanation of it, and the constants used for air (101325 Pa, 288.15 K, 287.053 J/(kg K), 9.80665 m/s²).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dive to the bottom of a swimming pool and your ears tell you that the pressure has gone up. The reason is simple: every layer of water has to hold up all the water above it. The deeper the layer, the more there is to hold, and the harder it is squeezed. In a liquid, whose density hardly changes when it is squeezed, each extra metre of depth adds the same amount of pressure. This is Stevin's law, and it explains barometers, dams, water towers and, in the end, why ships float.

## The idea in words

Pick out a slab of water, in imagination, in the middle of a still pool. It has weight, yet it does not fall. The surrounding water must be holding it up, and [pressure](pressure.md) is the only means a resting fluid has of pushing. The push on the bottom face must therefore be larger than the push on the top face, by exactly the weight of the slab. Pressure has to increase downwards, and the rate of increase is the weight of fluid per unit volume.

Nothing similar happens sideways, because no weight acts sideways. Along a horizontal line in one resting fluid, the pressure is the same everywhere.

## Statement of the law

In a fluid of uniform density $\rho$ at rest in a uniform gravitational field $g$, the pressure at depth $h$ below a surface where the pressure is $p_0$ is

$$
p(h) = p_0 + \rho g h .
$$

Here $p$ and $p_0$ are in pascals, $\rho$ in $\mathrm{kg/m^3}$, $g$ in $\mathrm{m/s^2}$ and $h$ in metres, positive downwards. If the surface is open to the air, $p_0$ is the atmospheric pressure, and $\rho g h$ is the *gauge* pressure, the excess over the atmosphere.

Behind this formula is a more general one, valid also when the density varies from place to place. With $z$ measured **upwards**,

$$
\frac{\dd p}{\dd z} = -\rho g,\qquad\text{or in vector form}\qquad \nabla p = \rho\,\vec g ,
$$

where $\vec g$ is the gravitational acceleration, pointing down. This is the **equation of hydrostatic equilibrium**.

## Derivation

![Left: a slab of fluid at rest between heights z and z + dz; the push from below balances the push from above plus the weight, as the arrow lengths show. Right: three connected vessels of different shape hold water at the same level; the dashed lines of equal pressure are horizontal, and the pressure depends only on the depth h, not on the shape or the amount of water](../../../figures/fluid-dynamics/fluid-statics/hydrostatic-equilibrium-and-vessels.svg)

**Vertical balance.** Take a slab with horizontal faces of area $A$, between heights $z$ and $z + \dd z$. Its mass is $\rho A\,\dd z$. Three vertical forces act on it: the push $p(z)\,A$ upwards on the bottom face, the push $p(z + \dd z)\,A$ downwards on the top face, and the weight $\rho g A\,\dd z$ downwards. The pressure on the sides is horizontal, because a fluid at rest pushes only along the normal. By [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md) the sum is zero:

$$
p(z)\,A - p(z + \dd z)\,A - \rho g A\,\dd z = 0 .
$$

Divide by $A\,\dd z$ and rearrange:

$$
\frac{p(z + \dd z) - p(z)}{\dd z} = -\rho g .
$$

In the limit $\dd z \to 0$ the left side is the derivative $\dd p/\dd z$.

**Horizontal balance.** Now take a thin horizontal cylinder of fluid, with end faces of area $A$ at two points at the same height. The weight, and the pushes on the curved side, have no component along the axis. The only forces along it are the pushes on the two ends, so $p_1 A - p_2 A = 0$ and $p_1 = p_2$. Hence $\partial p/\partial x = \partial p/\partial y = 0$. Together with the vertical result this is $\nabla p = \rho\,\vec g$.

**Integration.** Let $\rho$ and $g$ be constant, and let the free surface be at height $z_s$, with pressure $p_0$. Integrating from $z$ up to $z_s$,

$$
p_0 - p(z) = \int_z^{z_s}\left(-\rho g\right)\dd z' = -\rho g\,(z_s - z).
$$

Since $h = z_s - z$ is the depth, $p = p_0 + \rho g h$.

Two consequences follow at once. The free surface of a liquid at rest is horizontal, since $p = p_0$ all over it and equal pressure means equal height. And if $p_0$ is raised by some amount, the pressure rises by the same amount at every depth. That is **Pascal's principle**, on which hydraulic presses work.

## The shape of the vessel does not matter

The law contains the depth and nothing else about the vessel. It holds even at a point under an overhanging wall, with no water directly above it: go from the free surface to that point along vertical and horizontal steps inside the fluid. Vertical steps change $p$ by $\rho g$ times the change of depth, horizontal steps do not change it, and the total is $\rho g h$.

This looks strange when compared with the weight of the water, and is known as the **hydrostatic paradox**; Simon Stevin was the first to explain it. Consider a funnel-shaped bucket, with base radius $5\unit{cm}$, top radius $15\unit{cm}$ and height $30\unit{cm}$, full of water. It holds $10.2\unit{L}$, which weighs $100\unit{N}$. The extra force on the base due to the water is only

$$
\rho g h\,\pi r^2 = 1000\times9.81\times0.30\times\pi\times0.05^2\unit{N} = 23.1\unit{N}.
$$

The remaining $77\unit{N}$ is carried by the sloping walls: they push on the water along their normal, which has an upward part. In a vessel that narrows towards the top the walls push downwards on the water, and the force on the base is greater than the weight.

## Worked examples

**Ten metres of water.** With $\rho = 1000\unit{kg/m^3}$, $g = 9.81\unit{m/s^2}$ and $p_0 = 101.3\unit{kPa}$, at $h = 10\unit{m}$

$$
p = 101.3\unit{kPa} + 1000\times9.81\times10\unit{Pa} = 101.3\unit{kPa} + 98.1\unit{kPa} = 199.4\unit{kPa}.
$$

Every ten metres of water add nearly one atmosphere.

**The barometer.** Fill a long tube with mercury and turn it upside down in a dish. The column falls until its height is $H$, leaving almost a vacuum at the top. At the level of the dish the pressure inside equals the atmospheric pressure outside, so $p_0 = \rho g H$. For mercury, $\rho = 1.36\times10^4\unit{kg/m^3}$ and

$$
H = \frac{101\,325\unit{Pa}}{1.36\times10^4\unit{kg/m^3}\times9.81\unit{m/s^2}} = 0.759\unit{m},
$$

the familiar $760\unit{mm}$ of mercury. With water the column would be $10.3\unit{m}$. This is also the greatest height through which a suction pump can raise water: the atmosphere pushes the water up, and it can push no harder.

**The force on a dam.** A vertical wall of width $w = 50\unit{m}$ holds back water of depth $H = 20\unit{m}$. Air at pressure $p_0$ acts on both sides and cancels, so only $\rho g h$ counts. A strip between $h$ and $h + \dd h$ has area $w\,\dd h$, and

$$
F = \int_0^H \rho g h\,w\,\dd h = \tfrac12\rho g w H^2 = 9.81\times10^7\unit{N}.
$$

The deeper strips push harder, so the resultant acts low on the wall. Its height above the base is the average of $H - h$ weighted with the force:

$$
\frac{\int_0^H h\,(H - h)\,\dd h}{\int_0^H h\,\dd h} = \frac{H^3/6}{H^2/2} = \frac{H}{3} = 6.7\unit{m}.
$$

The load is greatest at the base, which is one reason why dams are thickest there.

## Checks and limits of the model

- **Dimensions.** $\rho g h$ has units $\mathrm{(kg\,m^{-3})(m\,s^{-2})\,m = kg\,m^{-1}\,s^{-2} = Pa}$.
- **No gravity.** With $g = 0$ the pressure is uniform, as inside an orbiting spacecraft, where a water drop has no "bottom".
- **Compressible fluids.** In a gas the density depends on the pressure. For air, treated as an ideal gas at uniform temperature $T$, $\rho = p/(R_s T)$ with $R_s = 287\unit{J/(kg\,K)}$, and the equilibrium equation becomes
$$
\frac{\dd p}{\dd z} = -\frac{p}{H_s},\qquad H_s = \frac{R_s T}{g}\quad\Rightarrow\quad p(z) = p_0\,e^{-z/H_s}.
$$
  At $T = 288\unit{K}$ the scale height is $H_s \approx 8.4\unit{km}$. For $z \ll H_s$, $e^{-z/H_s} \approx 1 - z/H_s$ gives back the linear law with the density at the ground. At $100\unit{m}$ the two differ by only $7\unit{Pa}$; at $1\unit{km}$ the linear law gives $89.3\unit{kPa}$ and the exponential $90.0\unit{kPa}$. The real atmosphere also cools with height, so this too is an approximation.
- **Fluid in motion.** The law requires zero acceleration. In a moving fluid, pressure also changes with speed. In a tank that accelerates, $\vec g$ must be replaced by $\vec g - \vec a$; if it accelerates sideways, the surface tilts.

## Common mistakes

- **Mixing up depth and height.** With $z$ upwards the sign is minus; with $h$ downwards it is plus. Choose one and check that the pressure grows downwards.
- **Forgetting $p_0$, or adding it twice.** Use absolute pressures throughout or gauge pressures throughout.
- **Comparing levels across different liquids.** Equal height guarantees equal pressure only if the two points can be joined through the *same* resting fluid. In a U-tube with oil on water, start from the interface and work up each side with its own density.
- **Multiplying $\rho g H$ by the area of a vertical wall.** The pressure varies along the wall; use the integral, or the mean pressure $\tfrac12\rho g H$.

## Connections

The law follows from the isotropy of [pressure](pressure.md) and the balance of forces. The difference of pressure between the bottom and the top of a submerged body gives *buoyancy*, and the pressure below a curved liquid surface combined with $\rho g h$ gives the rise of liquids in thin tubes, *capillarity*. When the fluid accelerates, the missing term $\rho$ times acceleration turns $\nabla p = \rho\,\vec g$ into the *Euler equation*. A density that varies with height leads to *stratification*, and the exponential law for a gas is the starting point of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).
