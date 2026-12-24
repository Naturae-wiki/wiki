---
id: fluid-dynamics/fluid-statics/buoyancy
title: "Archimedes' principle and buoyancy"
summary: "A body immersed in a fluid feels an upward force equal to the weight of the fluid it displaces."
prerequisites: [fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [fluid-statics, buoyancy, archimedes-principle, floating-bodies, density]
aliases: [principio di Archimede, spinta di Archimede, galleggiamento]
references:
  - title: Archimedes' principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Archimedes'_principle
    license: CC-BY-SA-4.0
    note: Checked the statement for wholly and partly immersed bodies, the density from weight and apparent immersed weight, and that surface tension is not included.
  - title: Buoyancy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Buoyancy
    license: CC-BY-SA-4.0
    note: Checked stability with the centre of mass below or above the centre of buoyancy, the loss of buoyancy on compression, and that a block touching the bottom need not be pushed up.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A stone lifted under water feels lighter than the same stone in air, and a beach ball pushed under the surface struggles to come back up. In both cases the water pushes upwards. The remarkable thing is how simple the size of this push is: it equals the weight of the water that would fill the space taken by the body. What the body is made of, how it is shaped and how deep it lies do not enter. This is Archimedes' principle, and it decides what sinks, what floats, and how deep a ship sits in the sea.

## The idea in words

A fluid at rest presses on every part of the surface of a submerged body, always at right angles to it. The pressure grows with depth, so the lower parts are pushed harder than the upper parts. The sideways pushes cancel, the vertical ones do not, and an upward force is left over.

Its size follows from a thought experiment. Take the body away and let water fill the hole, with everything else as before. This piece of water is in equilibrium, like the rest of the fluid, so the surrounding fluid must push it up with a force equal to its weight. But the surrounding fluid cannot know what is inside the boundary. It pushes on the boundary in the same way whether water, wood or iron is behind it. So the force on the body is the weight of the water that has been replaced.

## Statement

Let a body be wholly or partly immersed in a fluid at rest, and let $V$ be the volume of its immersed part, the **displaced volume**. If the fluid has uniform density $\rho$, the resultant of the pressure forces on the body, called the **buoyant force**, is

$$
\vec F_\text{b} = -\rho V\,\vec g,\qquad F_\text{b} = \rho V g ,
$$

directed upwards. Here $\rho$ is in $\mathrm{kg/m^3}$, $V$ in $\mathrm{m^3}$, the gravitational acceleration $\vec g$ points down with magnitude $g$ in $\mathrm{m/s^2}$, and the force is in newtons. Its line of action passes through the **centre of buoyancy** $B$, the centroid of the displaced volume.

Note which density appears: that of the *fluid*. The density of the body enters only in its weight.

## Derivation

**A block.** Consider an upright block with horizontal faces of area $A$ at depths $h_1$ and $h_2 > h_1$. By [Stevin's law](hydrostatic-pressure.md) the pressures there are $p_0 + \rho g h_1$ and $p_0 + \rho g h_2$. The forces on opposite vertical sides cancel, because the pressure at each depth is the same. The net upward force is

$$
F_\text{b} = (p_0 + \rho g h_2)A - (p_0 + \rho g h_1)A = \rho g A(h_2 - h_1) = \rho g V .
$$

The surface pressure $p_0$ cancels, and only the difference of depth matters, not the depth.

**Any shape.** Let $S$ be the surface of a fully immersed body and $\vers n$ its outward normal. The fluid pushes inwards, so an element $\dd A$ receives the force $-p\,\vers n\,\dd A$. By the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) in its form for a scalar field,

$$
\vec F_\text{b} = -\oint_S p\,\vers n\,\dd A = -\int_V \nabla p\,\dd V .
$$

The pressure $p$ inside $V$ is the one that would exist in the fluid filling that space, where $\nabla p = \rho\,\vec g$. Therefore

$$
\vec F_\text{b} = -\int_V \rho\,\vec g\,\dd V = -\rho V\,\vec g .
$$

The first equality also covers a fluid whose density varies with height: the force is then the weight of the stratified fluid that would take the body's place.

**A floating body.** Apply the same argument to the immersed part, closed by the horizontal plane of the water surface. On that plane the pressure is $p_0$, the same that the air exerts on the part above. The constant $p_0$ acts all round the body and has no resultant. What is left is $\rho g$ times the immersed volume. (The weight of the displaced air is neglected.)

**The point of application.** The torque of the pressure forces about the origin is $-\oint_S p\,\vec r\times\vers n\,\dd A = -\int_V \vec r\times\nabla p\,\dd V$. With $\nabla p = \rho\,\vec g$ this equals

$$
\vec\tau = -\rho\left(\int_V \vec r\,\dd V\right)\times\vec g = \vec r_B\times\left(-\rho V\,\vec g\right),
$$

where $\vec r_B$ is the centroid of $V$. It is the torque of the whole buoyant force applied at $B$.

## Sinking and floating

For a fully immersed body of volume $V_\text{b}$ and mean density $\rho_\text{b}$, the upward resultant of buoyancy and weight is

$$
F_\text{net} = (\rho - \rho_\text{b})\,V_\text{b}\,g .
$$

If $\rho_\text{b} > \rho$ it sinks, if $\rho_\text{b} < \rho$ it rises, and if the densities are equal it stays where it is. A body that rises comes partly out of the water until the weights balance, $\rho V = \rho_\text{b}V_\text{b}$. The immersed fraction is

$$
\frac{V}{V_\text{b}} = \frac{\rho_\text{b}}{\rho} .
$$

It is the *mean* density that counts, with all cavities included. A steel ship floats because most of its volume is air.

## Will it stay upright?

Equilibrium requires more than equal forces: the weight, acting at the centre of mass $G$, and the buoyant force, acting at $B$, must lie on the same vertical line. For a fully immersed body the equilibrium is stable if $G$ lies below $B$. For a floating body $G$ may be *above* $B$ and the body still be stable, because $B$ moves when the body tilts.

![Left: pressure forces on a submerged cube grow with depth, so the push from below exceeds the push from above. Middle and right: two floating blocks with half the density of water, tilted by 12 degrees. On the wide block the centre of buoyancy B shifts so far that the vertical through it meets the axis at M above the centre of mass G, and the pair of forces turns the block back. On the tall block M is below G and the tilt grows](../../../figures/fluid-dynamics/fluid-statics/buoyancy-and-stability.svg)

Take a floating block of width $b$ and length $\ell \ge b$, immersed to a depth $d$, and tilt it by a small angle $\theta$ about its long axis, the direction in which it turns over most easily. On the lower side a wedge enters the water, on the other side an equal wedge leaves it. At distance $x$ from the axis the added depth is $x\theta$. The first moment of volume changes by

$$
\int_{-b/2}^{b/2} x\,(x\theta)\,\ell\,\dd x = \frac{b^3\ell}{12}\,\theta .
$$

Divided by the displaced volume $b\,d\,\ell$, this is the sideways shift of $B$, namely $b^2\theta/12d$. The vertical through the new $B$ cuts the axis of the block at the **metacentre** $M$, at a height

$$
BM = \frac{b^2}{12\,d}
$$

above $B$. The block is stable if $M$ is above $G$. For a relative density of $0.5$ and height $h$, $d = h/2$ and $G$ is $h/4$ above $B$. Stability requires $b^2/6h > h/4$, or $b > 1.22\,h$. Wide blocks float flat, and tall ones fall over.

## Worked examples

**An iceberg.** With densities $917\unit{kg/m^3}$ for ice and $1025\unit{kg/m^3}$ for sea water, the immersed fraction is $917/1025 = 0.895$. Only about one tenth is visible.

**Is it gold?** An object weighs $4.905\unit{N}$ in air (mass $500\unit{g}$) and pulls on a string with $4.578\unit{N}$ when hanging in water. The buoyant force is $0.327\unit{N}$, so the displaced volume is

$$
V = \frac{0.327\unit{N}}{1000\unit{kg/m^3}\times9.81\unit{m/s^2}} = 3.33\times10^{-5}\unit{m^3},
$$

and the density is $0.500\unit{kg}/3.33\times10^{-5}\unit{m^3} = 1.50\times10^4\unit{kg/m^3}$. Pure gold has $1.93\times10^4\unit{kg/m^3}$ and would have given $4.651\unit{N}$. The object is not pure gold, and no one had to measure its shape.

**A helium balloon.** At $20\,^\circ\mathrm{C}$ and one atmosphere, air has density $1.204\unit{kg/m^3}$ and helium $0.166\unit{kg/m^3}$. A balloon of radius $15\unit{cm}$ has volume $0.01414\unit{m^3}$. It displaces $17.0\unit{g}$ of air and contains $2.35\unit{g}$ of helium, if the small extra pressure inside is ignored. It can lift $14.7\unit{g}$, rubber and string included.

## Checks and limiting cases

- **Dimensions.** $\rho V g$ is in $\mathrm{(kg/m^3)\,m^3\,(m/s^2) = N}$.
- **Body made of the fluid.** For $\rho_\text{b} = \rho$ the net force is zero, as in the thought experiment.
- **No gravity.** With $g = 0$ the pressure is uniform and there is no buoyancy. Bubbles in an orbiting spacecraft do not rise.
- **Very light body.** For $\rho_\text{b} \to 0$ the immersed fraction tends to zero.

## Common mistakes and limits

- **Using the density of the body, or its whole volume, in $\rho Vg$.** Use the fluid's density and the immersed volume.
- **Thinking that buoyancy grows with depth.** Pressure does, but the difference between bottom and top does not, as long as $\rho$ and $V$ stay the same. A diver's air spaces are squeezed, so $V$ falls with depth and buoyancy *decreases*.
- **Adding buoyancy to the pressure forces.** It *is* their resultant.
- **Forgetting that fluid must reach the surface below.** A plate pressed flat on the bottom, with no water under it, is not pushed up by the water. The integral over the closed surface no longer applies.
- **Thinking that the scale does not notice.** The body pushes the fluid down as hard as the fluid pushes it up. A beaker on a scale reads more when a hanging stone is lowered into it, by exactly $\rho Vg$.
- **Applying it to accelerating fluids unchanged.** The result assumes hydrostatic pressure. *Drag* and other forces appear when the body moves, and on a very small body *surface tension* can be larger than buoyancy.

## Connections

The principle is [hydrostatic pressure](hydrostatic-pressure.md) summed over a closed surface. When the density of the fluid itself varies with height, a displaced parcel feels a net force $(\rho - \rho_\text{b})Vg$ that may bring it back or carry it away: this is the starting point of *stratification* and of *convection*. A sphere sinking under gravity, buoyancy and viscous drag reaches a [terminal velocity](../../mechanics/newtonian-dynamics/terminal-velocity.md) that can be used to measure viscosity.
