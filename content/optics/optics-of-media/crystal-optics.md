---
id: optics/optics-of-media/crystal-optics
title: Crystal optics
summary: 'Propagation of light in anisotropic crystals: index ellipsoid, uniaxial and biaxial media.'
prerequisites: [optics/wave-optics/birefringence, optics/optics-of-media/lorentz-oscillator-model]
tags: [optics, crystals, index-ellipsoid, permittivity-tensor, biaxial-crystals, conical-refraction]
aliases: [ottica cristallina, ellissoide degli indici, cristalli uniassici e biassici]
references:
  - title: Birefringence
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Birefringence
    license: CC-BY-SA-4.0
    note: Source of the principal indices of muscovite and topaz at 590 nm; checked that biaxial crystals have three distinct indices and two directions without birefringence.
  - title: Conical refraction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Conical_refraction
    license: CC-BY-SA-4.0
    note: Checked the prediction by Hamilton and the observation by Lloyd in aragonite, both in 1832, and the definitions of internal and external conical refraction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine an electron held in a crystal by three pairs of springs at right angles, each pair with its own stiffness. A field along a soft pair displaces it easily; a field along a stiff pair does so with difficulty. A field in an oblique direction displaces it more towards the soft side, so the electron does not move along the field. Everything unusual that crystals do to light comes from this: the response depends on direction, and it is not parallel to its cause.

If two of the three stiffnesses are equal the crystal has one special direction. This is the uniaxial case, treated in [birefringence](../wave-optics/birefringence.md). Here all three may differ. The algebra becomes heavy, but a single geometrical object contains the answer. It is a sphere stretched by different amounts along three perpendicular axes, the **index ellipsoid**. Cut it through the centre with a plane perpendicular to the direction of the wave: the cut is an ellipse, whose two half-axes are the two refractive indices and point along the two allowed polarizations.

## The permittivity tensor

In an anisotropic medium with a linear response, the displacement $\vec D$, in $\mathrm{C/m^2}$, and the electric field $\vec E$, in $\mathrm{V/m}$, are related by nine numbers:

$$
D_i = \varepsilon_0\sum_j\varepsilon_{ij}E_j .
$$

We assume that the crystal does not absorb at the frequency considered, is not magnetic, and does not rotate the plane of polarization as quartz does along its axis. Then the $\varepsilon_{ij}$ are real, and **symmetric**, $\varepsilon_{ij} = \varepsilon_{ji}$. For slowly varying fields the reason is energy. The work per unit volume needed to change the field is $\sum_iE_i\,\dd D_i = \varepsilon_0\sum_{ij}\varepsilon_{ij}E_i\,\dd E_j$. It can be the differential of a stored energy only if the coefficient of $\dd E_j$, differentiated with respect to $E_i$, equals the coefficient of $\dd E_i$ differentiated with respect to $E_j$. This is $\varepsilon_{ij} = \varepsilon_{ji}$. (At optical frequencies the same result holds under the assumptions above; we take it for granted.)

A real symmetric matrix can be [diagonalized](../../algebra/linear-algebra/spectral-theorem.md) by a rotation. So there are three perpendicular **principal axes** $x$, $y$, $z$ along which

$$
D_x = \varepsilon_0n_1^2E_x, \qquad D_y = \varepsilon_0n_2^2E_y, \qquad D_z = \varepsilon_0n_3^2E_z .
$$

$n_1$, $n_2$, $n_3$ are the **principal refractive indices**. We number them so that $n_1 \le n_2 \le n_3$. In the [Lorentz model](lorentz-oscillator-model.md), each comes from the resonances of one pair of springs. The symmetry of the crystal restricts them:

| Crystal system | Principal indices | Class |
|---|---|---|
| cubic | all equal | isotropic |
| trigonal, tetragonal, hexagonal | two equal | uniaxial |
| orthorhombic, monoclinic, triclinic | all different | biaxial |

## Why the ellipsoid works

Let a plane wave travel along the unit vector $\vec s$ with index $n$, so $\vec k = (n\omega/c)\,\vec s$. As shown for [birefringence](../wave-optics/birefringence.md), Maxwell's equations give

$$
\vec D = n^2\varepsilon_0\left[\vec E - \vec s\,(\vec s\cdot\vec E)\right] .
$$

The bracket is the part of $\vec E$ perpendicular to $\vec s$. So $\vec D \perp \vec s$, and $\vec D$ is parallel to the *transverse part* of $\vec E$. On the other hand, $\vec E$ follows from $\vec D$ by dividing: $E_i = \eta_iD_i/\varepsilon_0$, with $\eta_i = 1/n_i^2$. Insert this, and consider only components in the plane perpendicular to $\vec s$:

$$
\left[\eta\vec D\right]_\perp = \frac1{n^2}\,\vec D .
$$

This is an eigenvalue equation for a symmetric $2\times2$ matrix, $\eta$ restricted to that plane. It has two perpendicular eigenvectors, and its eigenvalues are $1/n_a^2$ and $1/n_b^2$. Now consider the surface

$$
\frac{x^2}{n_1^2} + \frac{y^2}{n_2^2} + \frac{z^2}{n_3^2} = 1 .
$$

The plane through the centre perpendicular to $\vec s$ cuts it in the ellipse $\vec r\cdot\eta\vec r = 1$, whose half-axes point along those eigenvectors and have lengths $1/\sqrt{1/n_a^2} = n_a$ and $n_b$. This proves the construction. In every direction there are two waves, with perpendicular $\vec D$ and in general different speeds. Any other polarization is a superposition of the two and changes as it travels.

![Left: index ellipsoid with exaggerated indices 1.3, 1.6 and 2.0. The plane perpendicular to the wave direction s cuts it in an ellipse; its half-axes give the two indices and the two directions of D. Right: the two indices in the x-z plane, drawn as distance from the centre along the direction of the wave. The circle and the ellipse cross in four points, which define the two optic axes, at the angle V from z.](../../../figures/optics/optics-of-media/index-ellipsoid-and-optic-axes.svg)

**Fresnel's equation.** The indices can also be found by algebra. Component by component, $D_i = n^2\varepsilon_0E_i - n^2\varepsilon_0s_i(\vec s\cdot\vec E)$ and $\varepsilon_0E_i = D_i/n_i^2$ give

$$
D_i\left(\frac1{n^2}-\frac1{n_i^2}\right) = -\varepsilon_0s_i\,(\vec s\cdot\vec E) .
$$

Divide by the bracket, multiply by $s_i$, sum over the three components and use $\vec s\cdot\vec D = 0$. If $\vec s\cdot\vec E \neq 0$,

$$
\frac{s_x^2}{n^{-2}-n_1^{-2}} + \frac{s_y^2}{n^{-2}-n_2^{-2}} + \frac{s_z^2}{n^{-2}-n_3^{-2}} = 0 .
$$

Cleared of denominators, it is quadratic in $1/n^2$: two solutions for each direction. If one $s_i$ is zero the equation gives only one of them, and the other is $n = n_i$.

## Uniaxial crystals

If $n_1 = n_2 = n_\text{o}$ and $n_3 = n_\text{e}$, the ellipsoid is a surface of revolution about $z$. (If $n_\text{e} < n_\text{o}$, as in calcite, the numbering by size is given up and $z$ remains the special axis.) For a wave at an angle $\theta$ to $z$, one half-axis of the cut always lies in the equator and has length $n_\text{o}$. The other lies in the plane of $z$ and $\vec s$ at the angle $\theta$ from the equator, and its length $n$ satisfies

$$
\frac{n^2\cos^2\theta}{n_\text{o}^2} + \frac{n^2\sin^2\theta}{n_\text{e}^2} = 1 ,
$$

the known formula for the extraordinary wave. Along $z$ the cut is a circle: the optic axis.

## Biaxial crystals: two optic axes

An optic axis is a direction in which the two indices coincide, that is, a circular cut. Look at directions $\vec s$ in the $x$-$z$ plane, at an angle $\theta$ from $z$. One half-axis is along $y$, with length $n_2$. The other lies in the $x$-$z$ plane, and its length goes from $n_1$ at $\theta = 0$ to $n_3$ at $\theta = 90^\circ$. Since $n_2$ is between the two, there is an angle $V$ at which they are equal:

$$
\frac{\cos^2V}{n_1^2} + \frac{\sin^2V}{n_3^2} = \frac1{n_2^2} \quad\Rightarrow\quad \tan^2V = \frac{n_1^{-2}-n_2^{-2}}{n_2^{-2}-n_3^{-2}} ,
$$

where the right side was written as $(\cos^2V+\sin^2V)/n_2^2$. By symmetry $-V$ is a solution too. An ellipsoid with three different axes has exactly two central circular sections, so there are **two optic axes**, always in the plane of the largest and the smallest index. The acute angle between them, $2V$ or $180^\circ - 2V$, is called the *axial angle* and is used to identify minerals.

**Conical refraction.** Along an optic axis every $\vec D$ perpendicular to $\vec s$ travels with the index $n_2$. But the energy flows perpendicular to $\vec E$, and $\vec E$ has a component along $\vec s$ that depends on the direction of $\vec D$. Let $\psi$ be the angle between $\vec D$ and $y$, and let $\vec p$ be the unit vector perpendicular to $\vec s$ and $y$. Then $\vec D = D(\cos\psi\,\uJ + \sin\psi\,\vec p)$. The $y$ part gives no component along $\vec s$. The other gives $\varepsilon_0\vec s\cdot\vec E = D\sin\psi\,\vec s\cdot\eta\vec p$, with $|\vec s\cdot\eta\vec p| = \sin V\cos V\,(n_1^{-2}-n_3^{-2})$. The transverse part of $\varepsilon_0\vec E$ is $\vec D/n_2^2$. So the ray is inclined to $\vec s$, in the plane of $\vec D$, by an angle whose tangent is

$$
n_2^2\sin V\cos V\left(\frac1{n_1^2}-\frac1{n_3^2}\right)|\sin\psi| .
$$

As $\psi$ turns by $180^\circ$ the ray direction describes a complete cone, which contains $\vec s$ itself ($\psi = 0$) and has its opposite side at $\psi = 90^\circ$. An unpolarized narrow beam sent along the axis opens into a hollow cone. William Rowan Hamilton predicted this *internal conical refraction* in 1832, and Humphrey Lloyd found conical refraction in a crystal of aragonite within months.

## Worked examples

**Mica.** Muscovite has $n_1 = 1.563$, $n_2 = 1.596$, $n_3 = 1.601$ at $590\unit{nm}$. The formula gives $V = 69.1^\circ$ from $z$. The acute angle between the axes is $180^\circ - 138.2^\circ = 41.8^\circ$, and it is bisected by $x$. For light along $x$ the two indices are $n_2$ and $n_3$, with a difference of $0.005$: a quarter-wave plate is $590\unit{nm}/(4\times0.005) = 30\unit{\mu m}$ thick. Mica splits easily into flat sheets nearly perpendicular to $x$, so such plates can be made with a blade.

The third decimals matter: if $n_3$ were $1.602$, $V$ would be $67^\circ$ and the axial angle $45^\circ$.

**Topaz.** With $1.618$, $1.620$, $1.627$, $V = 28.2^\circ$, and the acute angle $56.4^\circ$ is bisected by $z$. In the direction $\vec s = (1,1,1)/\sqrt3$ Fresnel's equation gives the indices $1.619$ and $1.624$.

**Aragonite.** With the approximate values $1.530$, $1.680$, $1.685$ the optic axes are $9.6^\circ$ from $x$, and the cone of rays has an opening of $2.0^\circ$. After $10\unit{mm}$ of crystal the light is a ring about $0.35\unit{mm}$ across.

## Checks and limiting cases

- **Isotropic.** If the three indices are equal the ellipsoid is a sphere, every cut a circle, $\vec D \parallel \vec E$.
- **Towards uniaxial.** For $n_2 \to n_1$, $V \to 0$ and the two axes merge along $z$. For $n_2 \to n_3$, $V \to 90^\circ$ and they merge along $x$. In both cases the angle of the cone tends to zero.
- **Along a principal axis.** For $\vec s$ along $x$ the cut has half-axes $n_2$ and $n_3$, as the diagonal tensor says directly.
- **Dimensions.** The ellipsoid lives in a space of pure numbers. It is not a surface in the crystal.

## Common mistakes and limits

- **Reading the index at the point where $\vec s$ meets the ellipsoid.** The index is found in the plane *perpendicular* to $\vec s$. An index belongs to the direction of $\vec D$, not to that of travel.
- **Confusing optic axes and principal axes.** The principal axes are three and perpendicular. The optic axes are one or two, and in a biaxial crystal they do not coincide with principal axes.
- **Speaking of ordinary and extraordinary waves in biaxial crystals.** In general both waves depend on direction and both have $\vec E$ not parallel to $\vec D$.
- **Taking the axes as fixed.** All the $n_i$ depend on wavelength, and so does $V$. In triclinic crystals the principal axes turn with it too. In monoclinic ones two of them do, while the third is fixed by the symmetry.
- **Forgetting the assumptions.** Absorption makes the tensor complex. A magnetic field, or a structure without a centre of symmetry, can add a rotation of the polarization, which the ellipsoid does not describe.

## Connections

The page generalizes [birefringence](../wave-optics/birefringence.md) and gives the [Lorentz oscillator](lorentz-oscillator-model.md) three stiffnesses. *Phase matching* chooses the direction of $\vec s$ so that waves of different frequency have the same index. An applied voltage or a stress deforms the ellipsoid slightly, which is the basis of electro-optic modulators and of photoelasticity.
