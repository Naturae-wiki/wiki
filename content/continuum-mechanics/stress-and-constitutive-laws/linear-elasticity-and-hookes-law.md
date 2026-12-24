---
id: continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law
title: "Linear elasticity and Hooke's law"
summary: "The linear relation between stress and strain in elastic solids, with the elastic constants."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/stress-tensor]
tags: [continuum-mechanics, elasticity, hookes-law, lame-parameters, anisotropy]
aliases: [elasticità lineare, legge di Hooke, legge di Hooke generalizzata]
references:
  - title: "Linear elasticity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linear_elasticity"
    license: "CC-BY-SA-4.0"
    note: "Text only: stiffness tensor, reduction to 21 constants by symmetry, 2 constants for isotropic media and 3 for cubic symmetry."
  - title: "Elastic waves in bearing raceways: the forward and inverse problem"
    author: "Jessica J. Kent, Matheus de C. Loures, Art L. Gower"
    url: "https://arxiv.org/abs/2412.14928"
    license: "CC-BY-4.0"
    note: "Eq. 2.5: isotropic Hooke's law with the Lamé parameters."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spring stretched a little pulls back with a force proportional to the stretch, and returns to its length when released. A piece of steel, glass or rock does the same at every point, but in three dimensions "the stretch" and "the pull" are not single numbers. The deformation is described by the [strain tensor](../continuum-kinematics/strain-tensor.md) and the internal forces by the [stress tensor](stress-tensor.md). Hooke's law for a solid says that each component of stress is a linear combination of the components of strain.

The coefficients of that combination are the **elastic constants**, and they are all that linear elasticity needs to know about a material. How many are there? In the most general crystal, 21. In a material that behaves in the same way in every direction, just 2.

## Statement

Assume that the material is **elastic** (the stress depends only on the present strain, not on its history or its rate), that the reference state is free of stress, and that strains and rotations are small. Expanding the stress in powers of the strain and keeping the first non-zero term gives the **generalized Hooke's law**

$$
\sigma_{ij}=C_{ijkl}\,\varepsilon_{kl},
$$

with sums from 1 to 3 over repeated indices. The strain is a pure number, so the **stiffness tensor** $C_{ijkl}$ is measured in pascals. For ordinary solids its components are tens or hundreds of gigapascals, $1\unit{GPa}=10^9\unit{Pa}$.

For an **isotropic** material, one with no preferred directions, the law reduces to

$$
\sigma_{ij}=\lambda\,\varepsilon_{kk}\,\delta_{ij}+2\mu\,\varepsilon_{ij},
$$

where $\lambda$ and $\mu$ are the **Lamé parameters**, in pascals, and $\varepsilon_{kk}$ is the relative change of volume. This $\lambda$ has nothing to do with a stretch or a wavelength.

## Counting the constants

A tensor with four indices has $3^4=81$ components. Three facts reduce them.

1. **Symmetric stress.** $\sigma_{ij}=\sigma_{ji}$ for every strain, so $C_{ijkl}=C_{jikl}$.
2. **Symmetric strain.** $\varepsilon_{kl}=\varepsilon_{lk}$, so only the part of $C$ symmetric in $k$ and $l$ matters and we can take $C_{ijkl}=C_{ijlk}$. Each pair now has 6 values (11, 22, 33, 23, 13, 12), and $C$ becomes a $6\times6$ table with 36 entries.
3. **Stored energy.** In a small change of strain the stresses do the work $\dd W=\sigma_{ij}\,\dd\varepsilon_{ij}$ per unit volume. If the material stores that work as an energy density $W$ which depends only on the strain, then $\sigma_{ij}=\partial W/\partial\varepsilon_{ij}$ and the mixed second derivatives of $W$ are equal, which means $C_{ijkl}=C_{klij}$. The table is symmetric: 6 diagonal entries and 15 above the diagonal, 21 in all.

Integrating along the straight path from zero to the final strain, where stress and strain grow together, gives the **elastic energy density**

$$
W=\tfrac12\,C_{ijkl}\,\varepsilon_{ij}\varepsilon_{kl}=\tfrac12\,\sigma_{ij}\,\varepsilon_{ij},
$$

in $\mathrm{J/m^3}$, the counterpart of $\tfrac12kx^2$ for a spring (see [elastic potential energy](../../mechanics/work-and-energy/elastic-potential-energy.md)).

## The isotropic law, derived

In an isotropic material no direction is special except those picked out by the strain itself. This is enough to find the law.

**Stress and strain share their principal axes.** Choose axes along the principal directions of the strain, so that $\varepsilon$ is diagonal with entries $\varepsilon_1,\varepsilon_2,\varepsilon_3$. Rotate the whole experiment by $180^\circ$ about $x_1$. A diagonal strain is unchanged, and since the material looks the same after the rotation, the stress must be unchanged too. But this rotation reverses $x_2$ and $x_3$, and so changes the sign of $\sigma_{12}$ and $\sigma_{13}$. A number equal to its opposite is zero. The same rotation about $x_2$ gives $\sigma_{23}=0$. So the stress is diagonal in the same axes.

**Two constants.** By linearity $\sigma_1=a\varepsilon_1+b\varepsilon_2+b'\varepsilon_3$. Exchanging the directions 2 and 3 by a rotation of $90^\circ$ about $x_1$ cannot change $\sigma_1$, so $b=b'$. Rotations that permute the axes show that the same $a$ and $b$ appear in $\sigma_2$ and $\sigma_3$. Then

$$
\sigma_1=a\varepsilon_1+b(\varepsilon_2+\varepsilon_3)=b\,(\varepsilon_1+\varepsilon_2+\varepsilon_3)+(a-b)\,\varepsilon_1 .
$$

Call $\lambda=b$ and $2\mu=a-b$. In principal axes the stress is the matrix $\lambda\operatorname{tr}(\varepsilon)\,I+2\mu\,\varepsilon$. Both terms rotate as tensors, so the equality holds in all axes, and this is the isotropic law above.

**The inverse law.** Take the trace: $\sigma_{kk}=(3\lambda+2\mu)\,\varepsilon_{kk}$. Substitute $\varepsilon_{kk}$ back and solve for the strain:

$$
\varepsilon_{ij}=\frac1{2\mu}\left(\sigma_{ij}-\frac{\lambda}{3\lambda+2\mu}\,\sigma_{kk}\,\delta_{ij}\right).
$$

Shear and volume are now separate. Off the diagonal $\sigma_{12}=2\mu\varepsilon_{12}=\mu\gamma_{12}$, so $\mu$ is the resistance to a change of angle. The trace shows that the resistance to a change of volume is governed by $\lambda+\tfrac23\mu$.

## Worked example 1: from strain gauges to stress

On the free surface of a steel part, three gauges have given $\varepsilon_{11}=400\times10^{-6}$, $\varepsilon_{22}=-100\times10^{-6}$ and $\varepsilon_{12}=350\times10^{-6}$ (the example of the [strain page](../continuum-kinematics/strain-tensor.md)). Take $\lambda=115\unit{GPa}$ and $\mu=77\unit{GPa}$, typical of steel. The missing strain $\varepsilon_{33}$ is not zero. What vanishes is the *stress* $\sigma_{33}$, because nothing pulls on a free surface:

$$
0=\lambda(\varepsilon_{11}+\varepsilon_{22}+\varepsilon_{33})+2\mu\varepsilon_{33}\quad\Rightarrow\quad
\varepsilon_{33}=-\frac{\lambda}{\lambda+2\mu}(\varepsilon_{11}+\varepsilon_{22})=-\frac{115}{269}\cdot300\times10^{-6}=-128\times10^{-6}.
$$

The surface sinks as the part is stretched. Now $\varepsilon_{kk}=172\times10^{-6}$, $\lambda\varepsilon_{kk}=19.8\unit{MPa}$, and

$$
\sigma_{11}=19.8+61.6=81.4\unit{MPa},\quad \sigma_{22}=19.8-15.4=4.4\unit{MPa},\quad \sigma_{12}=2\cdot77\times10^3\unit{MPa}\cdot350\times10^{-6}=53.9\unit{MPa}.
$$

The principal stresses are $109$ and $-23.4\unit{MPa}$, and the energy density $W=\tfrac12\sigma_{ij}\varepsilon_{ij}=3.5\times10^4\unit{J/m^3}$. Assuming $\varepsilon_{33}=0$ instead would have given $\sigma_{11}=96\unit{MPa}$, wrong by $18\%$.

## Worked example 2: a crystal with three constants

A cubic crystal looks the same along its three axes, but not along its diagonals. It has three independent constants, usually called $C_{11}$, $C_{12}$ and $C_{44}$. In the axes of the crystal

$$
\sigma_{11}=C_{11}\varepsilon_{11}+C_{12}(\varepsilon_{22}+\varepsilon_{33}),\qquad\sigma_{12}=2C_{44}\,\varepsilon_{12},
$$

and similarly for the others. The isotropic case is $C_{12}=\lambda$, $C_{44}=\mu$, $C_{11}=\lambda+2\mu$, so the ratio $A=2C_{44}/(C_{11}-C_{12})$ equals 1 if there is isotropy.

Pull a long bar cut along the unit vector $\vec n$ with stress $\sigma$. Then $\sigma_{ij}=\sigma n_in_j$. Inverting the law, $\varepsilon_{11}=S_{11}\sigma_{11}+S_{12}(\sigma_{22}+\sigma_{33})$ and $\varepsilon_{12}=\sigma_{12}/(2C_{44})$, with

$$
S_{11}=\frac{C_{11}+C_{12}}{(C_{11}-C_{12})(C_{11}+2C_{12})},\qquad S_{12}=-\frac{C_{12}}{(C_{11}-C_{12})(C_{11}+2C_{12})}.
$$

The elongation along the bar is $\varepsilon_{ij}n_in_j$. With $P=n_1^2n_2^2+n_2^2n_3^2+n_3^2n_1^2$, and therefore $\sum_in_i^4=1-2P$, collecting the terms gives $\varepsilon_{ij}n_in_j=\sigma/Y$, where

$$
\frac1Y=S_{11}-2P\left(S_{11}-S_{12}-\frac1{2C_{44}}\right).
$$

For copper take $C_{11}=168$, $C_{12}=121$, $C_{44}=75\unit{GPa}$, so $A=3.2$. The stiffness $Y$ to a pull is $67\unit{GPa}$ along a cube edge ($P=0$), $130\unit{GPa}$ along a face diagonal ($P=\tfrac14$) and $190\unit{GPa}$ along a body diagonal ($P=\tfrac13$): almost three times as much. An ordinary copper wire consists of many small crystals. If they are oriented at random, the average is nearly isotropic, and two constants are enough again.

![Stiffness of a copper crystal to a pull, as distance from the centre, for all directions in the plane that contains a cube edge and a face diagonal. It is 67 GPa along the edges, 130 GPa along the face diagonal and 190 GPa along the body diagonal. The dashed circle, of radius 130 GPa, is what an isotropic solid with the same stiffness along the face diagonal would give](../../../figures/continuum-mechanics/stress-and-constitutive-laws/copper-directional-stiffness.svg)

## Checks

- **Fluid limit.** With $\mu=0$, $\sigma_{ij}=\lambda\varepsilon_{kk}\delta_{ij}$: only a pressure $p=-\lambda\,\Delta V/V$, no shear, as in a fluid at rest.
- **Inverse.** Inserting the strain from the inverse law in the direct law returns $\sigma_{ij}$, because $\lambda\varepsilon_{kk}=\lambda\sigma_{kk}/(3\lambda+2\mu)$ cancels the subtracted term.
- **Isotropic crystal.** If $A=1$, then $S_{11}-S_{12}=1/(C_{11}-C_{12})=1/(2C_{44})$ and $Y$ no longer depends on the direction.
- **Stability.** In principal axes $2W=\lambda(\varepsilon_{kk})^2+2\mu(\varepsilon_1^2+\varepsilon_2^2+\varepsilon_3^2)$. For this to be positive for every strain one needs $\mu>0$ and $3\lambda+2\mu>0$. A negative $\lambda$ is not excluded.

## Common mistakes and limits

- **Using $\sigma=Y\varepsilon$ component by component.** That holds only for a bar free to contract sideways. In general every normal stress depends on all three normal strains.
- **Confusing plane stress and plane strain.** A free surface has $\sigma_{33}=0$ and in general $\varepsilon_{33}\ne0$, as in example 1.
- **Dropping the 2.** $\sigma_{12}=2\mu\varepsilon_{12}$, or $\mu\gamma_{12}$ with the engineering shear.
- **Believing that linear means exact.** It is the first term of an expansion. Metals and rocks follow it only up to strains of the order of $10^{-3}$, beyond which they yield or break. Rubber is elastic at strains of order 1, but not linear.
- **Forgetting time and temperature.** Polymers creep under a constant load. A heated body also has a thermal strain, which must be subtracted before the law is applied.

## Connections

This page joins the geometry of the [strain tensor](../continuum-kinematics/strain-tensor.md) with the forces of the [stress tensor](stress-tensor.md). The one-dimensional law is the [spring force](../../mechanics/newtonian-dynamics/spring-force.md). The next page, *elastic moduli*, translates $\lambda$ and $\mu$ into the quantities measured in the laboratory. Inserted into the *balance equations*, Hooke's law gives *elastic waves*.
