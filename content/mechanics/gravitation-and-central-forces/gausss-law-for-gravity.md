---
id: mechanics/gravitation-and-central-forces/gausss-law-for-gravity
title: "Gauss's law for gravity"
summary: "The flux of the gravitational field through a closed surface is proportional to the enclosed mass."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field, geometry/vector-and-tensor-calculus/divergence-theorem]
tags: [gravity, fields, vector-calculus]
aliases: [teorema di Gauss per il campo gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Imagine wrapping a closed bag around some region of space and asking how much gravity passes in through its surface. You may stretch the bag, dent it, or make it a cube: the total never changes, as long as the same mass is inside. **Gauss's law for gravity** says this precisely. The total inward flow of the field through a closed surface measures the mass inside, and nothing else. The law contains the same physics as Newton's inverse square, but it turns some hard sums over many masses into one line of algebra.

## Statement

Let $\vec g$ be the [gravitational field](gravitational-field.md), in $\mathrm{m/s^2}$. Divide a closed surface $S$ into small elements, each described by a vector $\dd\vec A$, in $\mathrm{m^2}$, perpendicular to the element and pointing *outwards*. The **flux** through an element is $\vec g\cdot\dd\vec A$: the area times the component of the field along the outward normal. The law is

$$
\oint_S\vec g\cdot\dd\vec A = -4\pi G\,M_\text{enc},
$$

where $M_\text{enc}$ is the total mass inside $S$, in kilograms, and $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$. The minus sign is there because gravity points towards masses, hence inwards through the surface.

**Dimensions.** The left side is an acceleration times an area, $[L]^3[T]^{-2}$. On the right, $G$ has dimensions $[L]^3[M]^{-1}[T]^{-2}$, and multiplying by a mass gives the same.

## Why it is true

Start with a point mass $M$ at the centre of a sphere of radius $r$. The field has strength $GM/r^2$ and points straight inwards all over the sphere, so the flux is

$$
-\frac{GM}{r^2}\cdot4\pi r^2 = -4\pi GM .
$$

The radius cancels. The area grows as $r^2$ while the field falls as $1/r^2$: this is where the inverse square enters.

Now let the surface have any shape. Look at it through a narrow cone with its tip at $M$ and solid angle $\dd\Omega$. At distance $r$ the cone has cross-section $r^2\,\dd\Omega$. If the surface is tilted there by an angle $\alpha$, the cone cuts from it the larger area $\dd A = r^2\,\dd\Omega/\cos\alpha$. But only the component $g\cos\alpha$ of the field counts for the flux, so the tilt cancels, and then so does the distance:

$$
\vec g\cdot\dd\vec A = -\frac{GM}{r^2}\cos\alpha\cdot\frac{r^2\,\dd\Omega}{\cos\alpha} = -GM\,\dd\Omega .
$$

A mass inside sees the surface in every direction, and the solid angles add up to $4\pi$. (On a dented surface a cone may leave, re-enter and leave again; the extra crossings cancel in pairs.) For a mass *outside*, a cone that enters the surface must also leave it. The two crossings contribute $+GM\,\dd\Omega$ and $-GM\,\dd\Omega$, and cancel. Finally, fields of many masses add, and so do their fluxes: the law holds for any distribution of mass.

![Left: a cone from the mass M inside a closed surface crosses it once; a cone from the mass M′ outside crosses it twice, with opposite contributions. Right: field strength against distance from the Earth's centre. The solid curve uses the enclosed mass of a layered Earth and peaks at the edge of the dense core; the dashed line is a uniform sphere of the same mass. Outside they coincide.](../../../figures/mechanics/gravitation-and-central-forces/gauss-gravity-flux-and-earth.svg)

## Using it with symmetry

The law is always true, but it gives $\vec g$ itself only when symmetry already tells us its direction, and that its strength is the same over a well-chosen surface. Three cases cover most uses.

**Sphere.** If the density depends only on the distance from a centre, $\vec g$ is radial. A sphere of radius $r$ gives $-g\cdot4\pi r^2 = -4\pi GM_\text{enc}$, that is $g(r) = GM_\text{enc}(r)/r^2$. This is the [shell theorem](shell-theorem.md): only the mass closer to the centre counts.

**Infinite plane sheet**, with $\sigma$ kilograms per square metre. By symmetry the field is perpendicular to the sheet and equal on both sides. Take a flat box of face area $A$ that straddles it. The two faces give $-2gA = -4\pi G\sigma A$, and the sides give nothing, so $g = 2\pi G\sigma$ at any distance. **Example:** a wide layer of rock $1\unit{km}$ thick, of density $2670\unit{kg/m^3}$, has $\sigma = 2.67\times10^6\unit{kg/m^2}$ and adds $1.12\times10^{-3}\unit{m/s^2}$ to gravity on top of it. This is the *Bouguer correction* of [gravimetry](../../geophysics/solid-earth/gravimetry.md).

**Long straight cylinder**, with $\lambda$ kilograms per metre. A coaxial cylinder of radius $r$ and length $h$ outside it gives $-g\cdot2\pi rh = -4\pi G\lambda h$, so $g = 2G\lambda/r$. The field falls more slowly than for a sphere.

## Worked example: going down into the Earth

Does gravity increase or decrease on the way down? Earthquake waves tell us how density varies with depth. In the standard layered model the core has radius $3480\unit{km}$ and contains $1.94\times10^{24}\unit{kg}$, about a third of the mass of the Earth. At its edge,

$$
g = \frac{6.674\times10^{-11}\times1.94\times10^{24}}{(3.48\times10^6)^2} = 10.7\unit{m/s^2},
$$

*more* than the $9.8\unit{m/s^2}$ at the surface. Descending brings you closer to the core, and this outweighs the mass left above.

A general rule follows by differentiating $g = GM_\text{enc}/r^2$. A thin shell adds the mass $\dd M_\text{enc} = 4\pi r^2\rho\,\dd r$, so

$$
\frac{\dd g}{\dd r} = 4\pi G\rho - \frac{2g}{r} = 4\pi G\left(\rho - \tfrac23\bar\rho\right),
$$

where $\rho$ is the local density and $\bar\rho = 3M_\text{enc}/(4\pi r^3)$ the mean density below. Gravity grows with depth wherever the local density is less than two thirds of the mean density below. At the top of the mantle $\rho \approx 3400\unit{kg/m^3}$ and $\tfrac23\bar\rho \approx 3700\unit{kg/m^3}$: it does. **Check:** for a uniform ball $\rho = \bar\rho$ and $\dd g/\dd r = \tfrac43\pi G\rho$, the straight dashed line in the figure.

## The law at a point

Write the enclosed mass as $\int\rho\,\dd V$, and turn the flux into a volume integral with the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md):

$$
\int_V\nabla\cdot\vec g\;\dd V = -4\pi G\int_V\rho\,\dd V .
$$

This is true for *every* volume $V$, however small, so the integrands must agree:

$$
\nabla\cdot\vec g = -4\pi G\rho .
$$

Masses are the places where field lines end. With the [gravitational potential](gravitational-potential.md) $\phi$, defined by $\vec g = -\nabla\phi$, this becomes [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), $\nabla^2\phi = 4\pi G\rho$.

One consequence is surprising. In empty space $\nabla^2\phi = 0$, so the second derivatives of $\phi$ in the three directions add up to zero and cannot all be positive. The potential has no minimum there. No arrangement of fixed masses can hold a body in stable equilibrium in empty space by gravity alone.

## Common mistakes and limits

- **"No enclosed mass means no field."** It means no *net flux*. A small balloon in this room encloses almost no mass, yet $\vec g$ is $9.8\unit{m/s^2}$ throughout it.
- **"$\vec g$ in the law comes from the enclosed mass only."** It is the full field, with contributions from all masses. The outside ones cancel only in the total flux.
- **Using it without symmetry.** For a cube the law holds, but $\vec g$ varies over any simple surface and cannot be taken out of the integral.
- **Real sheets and cylinders end.** The formulas hold close to them, far from the edges.

The law belongs to Newtonian gravity. General relativity replaces it, and it is recovered when fields are weak and speeds are low.

## Connections

The law restates [universal gravitation](universal-gravitation.md) for fields. It has the same form as Gauss's law of electrostatics, with two differences: like masses attract, hence the minus sign, and mass has only one sign. So gravitational field lines end on masses and never start on one. In astrophysics, $g = GM_\text{enc}/r^2$ is one of the equations of [stellar structure](../../astrophysics/stars/stellar-structure.md).
