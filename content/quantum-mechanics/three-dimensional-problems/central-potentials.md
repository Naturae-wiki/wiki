---
id: quantum-mechanics/three-dimensional-problems/central-potentials
title: Central potentials
summary: Separation of the Schrodinger equation in spherical coordinates into a radial equation with centrifugal barrier.
prerequisites:
  - differential-equations/special-functions/spherical-harmonics
  - quantum-mechanics/one-dimensional-problems/infinite-square-well
tags: [quantum-mechanics, central-potential, angular-momentum, radial-equation]
aliases: [potenziali centrali, moto in un campo centrale]
references:
  - title: Particle in a spherically symmetric potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Particle_in_a_spherically_symmetric_potential
    license: CC-BY-SA-4.0
    note: Checked the reduction to a one-dimensional equation, the centrifugal barrier term, regularity at the origin and the spherical well levels from zeros of spherical Bessel functions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A potential energy is central when it depends only on the distance from a fixed point. The electron in a hydrogen atom, a nucleon in the average field of a nucleus and two atoms bound in a molecule are all described, at least to a first approximation, by such a potential. The symmetry under rotations turns a partial differential equation in three variables into an ordinary one in the distance alone.

## The idea in words

In classical mechanics a central force exerts no torque about the centre, so the angular momentum is conserved. The distance from the centre then evolves as if the particle moved on a line, in an [effective potential](../../mechanics/gravitation-and-central-forces/effective-potential.md) that contains an additional repulsive term, the centrifugal barrier. This term is the kinetic energy of the motion around the centre.

The quantum problem has the same structure. The angular momentum is conserved, but its square can take only the values $\hbar^2\ell(\ell+1)$ with $\ell=0,1,2,\dots$. The angular part of the wave function is known once and for all: it is a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md), whatever the potential. What remains is a one-dimensional problem for each $\ell$, and only this part depends on the force.

## Precise statement

A particle of mass $\mu$ has potential energy $V(r)$, where $r=|\vec r|$ is the distance from the centre. We write the mass as $\mu$ because $m$ will be a quantum number. For two particles interacting with each other, $\vec r$ is their separation and $\mu$ is their [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md). The stationary [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) is

$$
-\frac{\hbar^2}{2\mu}\nabla^2\psi+V(r)\,\psi=E\,\psi
$$

It has solutions of the form

$$
\psi(r,\theta,\varphi)=\frac{u(r)}{r}\,Y_\ell^m(\theta,\varphi),\qquad \ell=0,1,2,\dots,\quad m=-\ell,\dots,\ell
$$

where $\theta$ and $\varphi$ are the polar and azimuthal angles, and $u$ satisfies the **radial equation**

$$
-\frac{\hbar^2}{2\mu}\,u''(r)+\left[V(r)+\frac{\hbar^2\ell(\ell+1)}{2\mu r^2}\right]u(r)=E\,u(r),\qquad u(0)=0
$$

The bracket is the effective potential $V_\text{eff}(r)$, in joules, and its second term is the **centrifugal barrier**. For a bound state the normalization is $\int_0^\infty|u|^2\,\dd r=1$, so $u$ has units $\mathrm{m^{-1/2}}$, and $|u|^2\,\dd r$ is the probability of finding the particle at a distance between $r$ and $r+\dd r$, in any direction.

## Derivation

**Separation.** In spherical coordinates the Laplacian splits into a radial and an angular part:

$$
\nabla^2\psi=\frac1r\frac{\partial^2(r\psi)}{\partial r^2}+\frac1{r^2}\,\Lambda\psi,\qquad
\Lambda=\frac1{\sin\theta}\frac{\partial}{\partial\theta}\Big(\sin\theta\,\frac{\partial}{\partial\theta}\Big)+\frac1{\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}
$$

Spherical harmonics are eigenfunctions of the angular part, $\Lambda Y_\ell^m=-\ell(\ell+1)Y_\ell^m$. Insert $\psi=(u/r)Y_\ell^m$. The first term gives $u''Y_\ell^m/r$ and the second $-\ell(\ell+1)uY_\ell^m/r^3$. Multiplying the whole equation by $r/Y_\ell^m$ leaves the radial equation. The method is ordinary [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md).

**Why no state is lost.** The operator of the squared angular momentum is $\hat L^2=-\hbar^2\Lambda$. It contains only angles, so it commutes with $V(r)$ and with the radial derivatives, and therefore with the Hamiltonian. The same holds for $\hat L_z=-\mathrm i\hbar\,\partial/\partial\varphi$. We can then look for states with definite $E$, $\hat L^2=\hbar^2\ell(\ell+1)$ and $\hat L_z=\hbar m$ together. Since the $Y_\ell^m$ are complete on the sphere, every energy eigenfunction is a sum of such states with the same $E$.

**Normalization.** The volume element is $r^2\,\dd r\,\dd\Omega$, where $\dd\Omega=\sin\theta\,\dd\theta\,\dd\varphi$, and $\int|Y_\ell^m|^2\,\dd\Omega=1$. So $\int|\psi|^2r^2\,\dd r\,\dd\Omega=\int_0^\infty|u|^2\,\dd r$. Dividing by $r$ in the definition of $u$ has absorbed the factor $r^2$.

**Behaviour near the centre.** Suppose that $r^2V(r)\to0$ as $r\to0$, which includes the Coulomb potential. For $\ell\ge1$ the barrier dominates at small $r$ and the equation reduces to $u''=\ell(\ell+1)u/r^2$. Trying $u=r^s$ gives $s(s-1)=\ell(\ell+1)$, so $s=\ell+1$ or $s=-\ell$. The second solution is not normalizable at the origin and must be discarded. For $\ell=0$ the two behaviours are $u\sim r$ and $u\to c$, a constant. The constant is square integrable, but then $\psi\sim c/r$, and $\nabla^2(1/r)=-4\pi\delta(\vec r)$ contains a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) that no other term cancels. So $c=0$. In all cases

$$
u(r)\sim r^{\ell+1},\qquad \psi\sim r^\ell\qquad (r\to0)
$$

Only states with $\ell=0$ can have a nonzero probability density at the centre.

## Worked example: an electron in a spherical box

Let $V=0$ for $r<R$ and $V=+\infty$ for $r>R$, with an electron ($\mu=9.109\times10^{-31}\unit{kg}$) and $R=1.00\unit{nm}$. Set $k=\sqrt{2\mu E}/\hbar$. The wall requires $u(R)=0$.

**States with $\ell=0$.** The equation $u''=-k^2u$ with $u(0)=u(R)=0$ is the [infinite square well](../one-dimensional-problems/infinite-square-well.md) of width $R$. Hence $u=\sqrt{2/R}\,\sin(\nu\pi r/R)$ with $\nu=1,2,\dots$, and the lowest energy is

$$
E=\frac{\hbar^2\pi^2}{2\mu R^2}=0.0381\unit{eV}\times\pi^2=0.376\unit{eV}
$$

**States with $\ell=1$.** The regular solution of $u''=(2/r^2-k^2)u$ is

$$
u\propto\frac{\sin kr}{kr}-\cos kr
$$

which can be verified by differentiating twice. At small $r$ it behaves as $k^2r^2/3$, as expected. The condition $u(R)=0$ becomes $\tan kR=kR$, whose first positive root is $kR=4.493$. So $E=0.0381\unit{eV}\times4.493^2=0.769\unit{eV}$.

**General $\ell$.** The solutions are $u\propto kr\,j_\ell(kr)$, where $j_\ell$ is a spherical [Bessel function](../../differential-equations/special-functions/bessel-functions.md), and the energies come from its zeros. For $\ell=2$ the first zero is $5.763$, giving $1.266\unit{eV}$. The second level with $\ell=0$ follows at $4\times0.376=1.504\unit{eV}$.

![Left: centrifugal barriers for ℓ = 1 and ℓ = 2 in a spherical box of radius 1 nm, with the lowest level of each ℓ at 0.376, 0.769 and 1.266 eV. Right: the radial functions u of the three states; the larger ℓ is, the more the particle is pushed towards the wall](../../../figures/quantum-mechanics/three-dimensional-problems/spherical-well-effective-potential.svg)

The barrier has a visible effect on the position. The probability of finding the electron at $r<R/2$ is $0.500$ in the lowest $\ell=0$ state and $0.284$ in the lowest $\ell=1$ state.

## Checks

**Dimensions.** $\hbar^2/(\mu r^2)$ has units $\mathrm{J^2\,s^2/(kg\,m^2)}=\mathrm J$, the same as $V$.

**Bounds from cubes.** Enlarging a box with impenetrable walls lowers its ground-state energy. The cube of side $2R$ contains the sphere and the cube of side $2R/\sqrt3$ fits inside it. In units of $\hbar^2/2\mu R^2$ their ground-state energies are $3\pi^2/4=7.4$ and $9\pi^2/4=22.2$. The value for the sphere, $\pi^2=9.87$, lies between them.

**Classical limit.** For large $\ell$, $\hbar^2\ell(\ell+1)$ approaches the square of $L=\hbar\ell$, and the barrier becomes the classical $L^2/2\mu r^2$.

## Consequences for the spectrum

- **Degeneracy.** The number $m$ does not appear in the radial equation, so each level with given $\ell$ contains at least $2\ell+1$ independent states. This expresses the absence of a preferred direction in space.
- **Order of the levels.** The barrier grows with $\ell$, so the lowest energy for each $\ell$ increases with $\ell$. The ground state of a particle in a central potential therefore has $\ell=0$.
- **Nodes.** For a fixed $\ell$ the states can be labelled by the number $n_r=0,1,2,\dots$ of zeros of $u$ between the origin and the outer boundary. The energy increases with $n_r$, as for one-dimensional bound states.
- **Names.** States with $\ell=0,1,2,3$ are called s, p, d and f.

## Common mistakes

- **Treating $u$ as the wave function.** The density per unit volume is $|u|^2|Y_\ell^m|^2/r^2$. In the lowest state of the box $|u|^2$ is largest at $R/2$, while $|\psi|^2$ is largest at the centre.
- **Forgetting $u(0)=0$.** Without it the $\ell=0$ equation would accept cosines, and the box would get the false energy $\hbar^2\pi^2/8\mu R^2$.
- **Expecting a barrier for $\ell=0$.** With $\ell=0$ there is no barrier. The particle does not fall to the centre because localizing it costs kinetic energy.
- **Assuming that a shallow well always binds.** On a line, any attractive well with the same potential energy on both sides has a bound state. In three dimensions, a well of depth $V_0$ and radius $R$ binds only if $V_0>\pi^2\hbar^2/8\mu R^2$. With $u(0)=0$, the sine inside must reach its maximum before $R$ to join a decaying exponential outside.

## Limits and connections

The separation needs exact rotational symmetry. An external electric or magnetic field, a crystal environment or an interaction between spin and orbital motion modifies it. Potentials that grow like $1/r^2$ or faster at the origin, of either sign, fall outside the analysis above.

The most important case is the *Hydrogen atom*, where the Coulomb potential gives additional degeneracies between different values of $\ell$. For positive energies the same radial equation describes the deflection of particles by a target, the subject of *Scattering cross section* and *Partial wave expansion*. The algebraic origin of $\ell$ and $m$ is explained in *Angular momentum algebra*.
