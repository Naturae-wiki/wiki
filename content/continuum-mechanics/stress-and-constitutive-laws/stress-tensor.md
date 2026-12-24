---
id: continuum-mechanics/stress-and-constitutive-laws/stress-tensor
title: "Stress tensor"
summary: "The tensor giving the force per unit area on any surface through a point of a continuum, with traction and principal stresses."
prerequisites: [continuum-mechanics/continuum-kinematics/strain-tensor]
tags: [continuum-mechanics, stress, traction, tensors, principal-stresses]
aliases: [tensore degli sforzi, tensore delle tensioni, tensore di Cauchy]
references:
  - title: "Cauchy stress tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cauchy_stress_tensor"
    license: "CC-BY-SA-4.0"
    note: "Symmetry and six components, principal planes and stresses, greatest shear as half the difference of the extreme principal stresses, hydrostatic and deviatoric parts."
  - title: "Notes on rate equations in nonlinear continuum mechanics"
    author: "Daniel Aubram"
    url: "https://arxiv.org/abs/1709.10048"
    license: "CC-BY-4.0"
    note: "Definition 2.21, Theorems 2.1 and 2.2: traction as force per unit area, Cauchy's relation between traction, stress and normal, symmetry from angular momentum."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hang a weight from a rope and imagine cutting the rope at some height. To keep the lower part from falling, a force must act across the cut: the upper part pulls on the lower one. That force exists even when nobody cuts anything. It is the internal force which each part of a body exerts on its neighbour through the surface that separates them.

In a rope there is only one interesting way to cut. In a block of steel, a dam or the Earth's crust one can cut through the same point in any direction, and the force per unit area changes with the orientation of the cut. It may be a pull on one plane, a push on another and a sideways drag on a third. It looks as if one needed an infinite list of forces at every point. Cauchy's discovery is that nine numbers suffice, and that balance of torques reduces them to six. They form the **stress tensor**.

## Traction on a surface

Take a point $P$ inside a body, a small flat surface of area $\Delta A$ through it, and a unit normal $\vec n$ that chooses one of its two sides. Let $\Delta\vec F$ be the force exerted **by the material on the side towards which $\vec n$ points on the material on the other side**. The **traction** is

$$
\vec t(\vec n)=\lim_{\Delta A\to0}\frac{\Delta\vec F}{\Delta A},
$$

measured in pascals, $1\unit{Pa}=1\unit{N/m^2}$. Two assumptions of the classical theory are built in: neighbouring parts interact only by contact forces with a finite limit per unit area, and this limit depends on the surface only through its normal, not through its curvature. By [Newton's third law](../../mechanics/newtonian-dynamics/newtons-laws.md) the opposite side feels the opposite force:

$$
\vec t(-\vec n)=-\vec t(\vec n).
$$

The part of $\vec t$ along $\vec n$ is the **normal stress** $\sigma_n=\vec t\cdot\vec n$, positive if the two sides pull on each other (tension) and negative if they push (compression). The rest, of size $\tau=\sqrt{|\vec t|^2-\sigma_n^2}$, lies in the surface and is the **shear stress**.

## Why nine numbers are enough

Define $\sigma_{ij}$ as the component along $x_i$ of the traction on the surface whose normal is $\vec e_j$:

$$
\sigma_{ij}=t_i(\vec e_j).
$$

The second index names the face, the first the direction of the force. Many books use the opposite order; since the tensor will turn out to be symmetric, the numbers are the same.

Now consider a tiny tetrahedron at $P$ with three faces perpendicular to the axes and a fourth, inclined face of area $\Delta A$ and outward unit normal $\vec n$, whose components are positive. The face perpendicular to $x_j$ is the projection of the inclined one along $x_j$, so its area is $n_j\,\Delta A$. Its outward normal is $-\vec e_j$, so the force on it is $-\vec t(\vec e_j)\,n_j\,\Delta A$. If $h$ is the height of the tetrahedron over the inclined face, its volume is $h\,\Delta A/3$. Newton's second law, with density $\rho$, acceleration $\vec a$ and body force per unit mass $\vec b$ (for example gravity), reads

$$
t_i(\vec n)\,\Delta A-\sum_j\sigma_{ij}n_j\,\Delta A+\rho\,b_i\,\frac{h\,\Delta A}3=\rho\,a_i\,\frac{h\,\Delta A}3 .
$$

Divide by $\Delta A$ and let $h\to0$. Weight and inertia are proportional to the volume and disappear faster than the surface forces, which must therefore balance by themselves:

$$
t_i(\vec n)=\sigma_{ij}\,n_j ,
$$

where from now on a repeated index is summed from 1 to 3. This is **Cauchy's relation**. It holds whether or not the body is in equilibrium. If some components of $\vec n$ are negative, the same argument works with a tetrahedron in another octant. Since it turns the vector $\vec n$ into the vector $\vec t$ linearly, in any axes, $\sigma$ is a second-order [Cartesian tensor](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md): in axes rotated by the matrix $R$ its components are $\sigma'=R\,\sigma\,R^{\mathsf T}$.

## Why it is symmetric

Take a small cube of side $\ell$ and compute the torque about an axis through its centre parallel to $x_3$. On the faces perpendicular to $x_1$ act the forces $\pm\sigma_{21}\ell^2$ along $x_2$, with arm $\ell/2$: together they give the torque $\sigma_{21}\ell^3$. The faces perpendicular to $x_2$ carry $\pm\sigma_{12}\ell^2$ along $x_1$, which turn the cube the other way: $-\sigma_{12}\ell^3$. The [moment of inertia](../../mechanics/rigid-body/moment-of-inertia.md) of the cube is $\rho\ell^3\cdot\ell^2/6$, so its angular acceleration would be

$$
\frac{(\sigma_{21}-\sigma_{12})\,\ell^3}{\rho\,\ell^5/6}=\frac{6(\sigma_{21}-\sigma_{12})}{\rho\,\ell^2} ,
$$

which grows without limit as $\ell\to0$ unless $\sigma_{21}=\sigma_{12}$. The variation of stress across the cube only adds torques of order $\ell^4$ or smaller, too small to balance a term in $\ell^3$, and becomes irrelevant in the limit. The same holds for the other pairs of axes, so

$$
\sigma_{ij}=\sigma_{ji} .
$$

The argument assumes that no torques act on the material point by point, either in the volume or on the surfaces. They exist in some special cases, such as a magnetized body in a magnetic field, and then the mechanical stress need not be symmetric.

## Principal stresses and greatest shear

A symmetric matrix has three perpendicular [eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). If $\sigma\vec n=\sigma_I\vec n$, the traction on the plane with normal $\vec n$ is purely normal: no shear. So through every point there are three perpendicular planes free of shear. The eigenvalues $\sigma_1\ge\sigma_2\ge\sigma_3$ are the **principal stresses**. In principal axes $\sigma_n=\sigma_1n_1^2+\sigma_2n_2^2+\sigma_3n_3^2$, an average of the three with weights $n_i^2$ that sum to 1. Hence the normal stress on any plane lies between $\sigma_3$ and $\sigma_1$.

Between two principal directions, take $\vec n=(\cos\theta,0,\sin\theta)$ in the plane of $\sigma_1$ and $\sigma_3$. Then $\vec t=(\sigma_1\cos\theta,0,\sigma_3\sin\theta)$ and, projecting on $\vec n$ and on the tangent $(-\sin\theta,0,\cos\theta)$,

$$
\sigma_n=\frac{\sigma_1+\sigma_3}2+\frac{\sigma_1-\sigma_3}2\cos2\theta,\qquad
|\tau|=\frac{\sigma_1-\sigma_3}2\,|\sin2\theta| .
$$

As $\theta$ varies, the point $(\sigma_n,\tau)$ runs along a circle, **Mohr's circle**. The shear is greatest at $\theta=45^\circ$, where it equals $\tau_\text{max}=\tfrac12(\sigma_1-\sigma_3)$. A more general calculation shows that no other plane through the point does better.

It is often useful to separate the average normal stress, $\tfrac13\sigma_{kk}$, which tends to change the volume, from the rest:

$$
\sigma_{ij}=-p\,\delta_{ij}+s_{ij},\qquad p=-\tfrac13\sigma_{kk} .
$$

Here $p$ is the mean pressure and $s_{ij}$, with zero trace, is the **deviatoric stress**. In a fluid at rest there is no shear on any plane, so $\sigma_{ij}=-p\,\delta_{ij}$ and the traction $-p\,\vec n$ has the same size in all directions: this is the isotropy of [pressure](../../fluid-dynamics/fluid-statics/pressure.md).

## Worked example 1: a bar cut at an angle

A bar of cross-section $1.0\unit{cm^2}$ is pulled with $10\unit{kN}$ along $x_1$. Far from the ends the stress is uniform with one component, $\sigma_{11}=10^4\unit{N}/10^{-4}\unit{m^2}=100\unit{MPa}$. On a plane whose normal makes an angle $\theta$ with the axis, $\sigma_n=\sigma_{11}\cos^2\theta$ and $|\tau|=\sigma_{11}\sin\theta\cos\theta$.

| $\theta$ | $\sigma_n$ (MPa) | $\lvert\tau\rvert$ (MPa) |
|---|---|---|
| $0^\circ$ | $100$ | $0$ |
| $30^\circ$ | $75.0$ | $43.3$ |
| $45^\circ$ | $50.0$ | $50.0$ |
| $60^\circ$ | $25.0$ | $43.3$ |

A bar in pure tension therefore contains planes with strong shear. Materials that give way by sliding, such as many ductile metals, tend to do so on planes near $45^\circ$.

## Worked example 2: tension and shear together

At a point of a plate, in MPa, $\sigma_{11}=70$, $\sigma_{22}=10$, $\sigma_{12}=40$, and all components with an index 3 vanish. The principal stresses in the plane are the eigenvalues of the $2\times2$ matrix,

$$
\frac{70+10}2\pm\sqrt{\left(\frac{70-10}2\right)^2+40^2}=40\pm50=90\ \text{and}\ {-10} .
$$

The direction of the larger one is at $\tfrac12\arctan(40/30)=26.6^\circ$ from $x_1$. The third principal stress is zero, between the other two, so $\tau_\text{max}=\tfrac12(90+10)=50\unit{MPa}$. The point is compressed in one direction although both $\sigma_{11}$ and $\sigma_{22}$ are positive.

On the plane whose normal is at $60^\circ$ from $x_1$, $\vec n=(0.500,0.866)$ and $\vec t=\sigma\vec n=(69.6,28.7)\unit{MPa}$. Then $\sigma_n=59.6\unit{MPa}$ and $|\tau|=46.0\unit{MPa}$. As a check, $(59.6-40)^2+46.0^2=50^2$: the point lies on the circle.

![Left: the tractions, drawn to scale, on the four faces of a small element for the plane stress of example 2; opposite faces carry opposite forces. Right: the upper half of Mohr's circle for the same state. Each point gives the normal stress and the shear on one plane through the point; the dots on the horizontal axis are the principal stresses and the square is the plane with its normal at 60 degrees](../../../figures/continuum-mechanics/stress-and-constitutive-laws/traction-and-mohr-circle.svg)

## Checks

- **Dimensions.** $\sigma_{ij}$ is a force over an area, and $\vec n$ is a pure number, so $\vec t$ is in pascals too.
- **Invariants.** The trace does not change with the axes: $70+10=90-10$. Nor does the determinant of the plane block: $70\cdot10-40^2=-900=90\cdot(-10)$.
- **Equal principal stresses.** If $\sigma_1=\sigma_2=\sigma_3$, the circle shrinks to a point: no shear on any plane, whatever the size of the stress.

## Common mistakes and limits

- **Treating stress as a vector.** One cannot add the tractions on two different planes and get the traction on a third; one has to use $\sigma\vec n$.
- **Confusing stress and force.** The force needs the area on which the stress acts, and also the choice of a side.
- **Forgetting the third principal stress.** For a plate with $\sigma_1=90$, $\sigma_2=50$ and $\sigma_3=0$, the greatest shear is $45$, not $\tfrac12(90-50)=20$.
- **Mixing sign conventions.** Here tension is positive. Geologists and soil engineers often count compression as positive.
- **Mixing reference and current areas.** The tensor of this page, the **Cauchy stress**, uses the areas of the *deformed* body. For small strains the difference is negligible. For large ones, stresses referred to the original areas are different tensors.

The continuum picture fails at the scale of atoms, where the area $\Delta A$ no longer contains many bonds.

## Connections

The stress tensor is the dynamical partner of the [strain tensor](../continuum-kinematics/strain-tensor.md): same symmetry, same rule for principal axes. Nothing here depends on the material, so the page applies to solids and fluids alike. The *balance equations* say how the stress may vary from point to point; *Hooke's law* gives the stress in an elastic solid when the strain is known; *plasticity* asks which stresses a material can bear.
