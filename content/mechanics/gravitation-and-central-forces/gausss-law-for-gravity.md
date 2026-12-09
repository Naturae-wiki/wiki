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
**Gauss's law for gravity** relates the flux of the [gravitational field](gravitational-field.md) through a closed surface to the mass it encloses. It is equivalent to Newton's inverse-square law and is the gravitational analogue of Gauss's law in electrostatics.

## Integral form

For any closed surface $S$ enclosing a mass $M_\text{enc}$,

$$
\oint_S\vec g\cdot\dd\vec A = -4\pi G\,M_\text{enc}
$$

where $\dd\vec A$ points outward. The minus sign expresses that gravity points inward, towards the mass.

## Proof for a point mass

For a sphere of radius $r$ centred on a point mass $M$, $\vec g = -GM\vers{r}/r^2$ is antiparallel to $\dd\vec A$ and has constant magnitude, so the flux is $-\frac{GM}{r^2}\cdot4\pi r^2 = -4\pi GM$, independent of $r$. For any other closed surface around $M$ the flux is the same, because the flux through a surface element depends only on the solid angle it subtends, $\vec g\cdot\dd\vec A = -GM\,\dd\Omega$. A mass outside the surface contributes zero net flux, since its field lines enter and leave. Superposition extends the result to any distribution.

## Differential form

Using the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md), with $M_\text{enc} = \int\rho\,\dd V$,

$$
\nabla\cdot\vec g = -4\pi G\rho
$$

and with $\vec g = -\nabla\phi$ this becomes **Poisson's equation** $\nabla^2\phi = 4\pi G\rho$.

## Using the law

Gauss's law gives the field directly when symmetry fixes its direction and makes its magnitude constant on a suitable surface.

- **Spherical symmetry:** $g(r) = GM_\text{enc}(r)/r^2$, the [shell theorem](shell-theorem.md).
- **Infinite plane slab** of surface density $\sigma$: a pillbox gives $g = 2\pi G\sigma$ on each side, pointing towards the slab and independent of distance.
- **Infinite cylinder** of mass per unit length $\lambda$: $g = 2G\lambda/r$ outside.

**Example.** The density of the Earth increases with depth. Using $g(r) = GM_\text{enc}/r^2$, the field actually **increases** slightly as one goes down from the surface into the denser mantle, reaching a maximum near the core-mantle boundary, before falling to zero at the centre.

## Limits

In general relativity Gauss's law holds only in the weak-field, slow-motion limit. In Newtonian theory it is exact and also explains why a hollow planet would have zero gravity inside.
