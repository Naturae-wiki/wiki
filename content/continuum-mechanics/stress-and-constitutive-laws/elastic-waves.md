---
id: continuum-mechanics/stress-and-constitutive-laws/elastic-waves
title: "Elastic waves"
summary: "Longitudinal and transverse waves in elastic solids, including P and S waves and their speeds."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/balance-equations, continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [continuum-mechanics, elasticity, waves, p-waves, s-waves]
aliases: [onde elastiche, onde elastiche nei solidi, onde longitudinali e trasversali]
references:
  - title: "Elastic waves in bearing raceways: the forward and inverse problem"
    author: "Jessica J. Kent, Matheus de C. Loures, Art L. Gower"
    url: "https://arxiv.org/abs/2412.14928"
    license: "CC-BY-4.0"
    note: "Section 2.1, eqs. 2.1-2.5: isotropic Hooke's law, splitting into pressure and shear parts, P and S speeds from the Lamé parameters and density."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hit one end of a block of steel with a hammer. The other end does not feel the blow at once. The struck layer pushes the next one, which has inertia and takes a moment to move and push the one after. The disturbance travels through the block at a speed set by a contest between stiffness, which passes the push on, and density, which delays it.

In a fluid this story has one version, sound. In a solid it has two, because a solid resists two kinds of deformation. It resists being compressed, and it also resists being sheared: a layer that slides sideways drags its neighbour with it. So there are two waves with two different speeds. The faster one moves matter back and forth along its path, the slower one moves it across.

## The equation of motion of an elastic solid

Assume a homogeneous, isotropic, linear elastic solid with density $\rho$, Lamé parameters $\lambda$ and $\mu$, and small displacements $\vec u(\vec x,t)$, strains and rotations. Under these conditions the acceleration is $\partial^2\vec u/\partial t^2$, because the advective terms are of second order. Constant body forces such as weight only shift the equilibrium about which the solid vibrates, and are left out. [Cauchy's equation](balance-equations.md) and [Hooke's law](linear-elasticity-and-hookes-law.md) are then

$$
\rho\,\frac{\partial^2u_i}{\partial t^2}=\partial_j\sigma_{ij},\qquad \sigma_{ij}=\lambda\,\delta_{ij}\,\partial_ku_k+\mu\,(\partial_ju_i+\partial_iu_j),
$$

with $\partial_j=\partial/\partial x_j$ and repeated indices summed. Insert the second into the first. The constants come out of the derivatives:

$$
\partial_j\sigma_{ij}=\lambda\,\partial_i(\partial_ku_k)+\mu\,\partial_j\partial_ju_i+\mu\,\partial_i(\partial_ju_j)=(\lambda+\mu)\,\partial_i(\nabla\cdot\vec u)+\mu\,\nabla^2u_i .
$$

This gives the **Navier-Cauchy equation**

$$
\rho\,\frac{\partial^2\vec u}{\partial t^2}=(\lambda+\mu)\,\nabla(\nabla\cdot\vec u)+\mu\,\nabla^2\vec u .
$$

## Plane waves: exactly two speeds

Look for a plane wave travelling in the direction of the unit vector $\vec n$ with speed $v$, in which every point moves along a fixed vector $\vec a$:

$$
\vec u=\vec a\,g(s),\qquad s=\vec n\cdot\vec x-vt,
$$

where $g$ is any smooth function. Each $\partial_j$ gives a factor $n_j$ and a derivative with respect to $s$, each time derivative a factor $-v$. So $\partial^2_t\vec u=v^2\vec a\,g''$, $\nabla^2\vec u=\vec a\,g''$ and $\nabla(\nabla\cdot\vec u)=\vec n(\vec n\cdot\vec a)\,g''$. The common factor $g''$ cancels:

$$
(\rho v^2-\mu)\,\vec a=(\lambda+\mu)(\vec n\cdot\vec a)\,\vec n .
$$

Split $\vec a$ into a part along $\vec n$ and a part $\vec a_\perp$ perpendicular to it. The perpendicular part of the equation is $(\rho v^2-\mu)\,\vec a_\perp=0$. The part along $\vec n$ is $(\rho v^2-\lambda-2\mu)(\vec n\cdot\vec a)=0$. If $\lambda+\mu\ne0$ both can hold only in one of two ways.

- **Longitudinal wave:** $\vec a$ is parallel to $\vec n$ and
$$
v_P=\sqrt{\frac{\lambda+2\mu}{\rho}}=\sqrt{\frac{K+\frac43G}{\rho}} .
$$
- **Transverse wave:** $\vec a$ is perpendicular to $\vec n$ and
$$
v_S=\sqrt{\frac{\mu}{\rho}}=\sqrt{\frac G\rho} .
$$

Here $G=\mu$ and $K$ are the shear and bulk [moduli](elastic-moduli.md). There are two independent directions perpendicular to $\vec n$, so a transverse wave has two polarizations, like light. The names P and S come from seismology (*primary* and *secondary*, in order of arrival). The speed does not depend on the shape $g$ or on the frequency: in this model a pulse travels without changing its form.

![Deformed grids of a solid crossed by a plane wave travelling to the right, with exaggerated amplitude. Top, longitudinal wave: vertical lines crowd together and spread apart, the volume changes. Bottom, transverse wave: vertical lines are displaced up and down, every cell is sheared and its volume does not change](../../../figures/continuum-mechanics/stress-and-constitutive-laws/longitudinal-and-transverse-wave-grids.svg)

## Any motion: volume and rotation travel separately

The splitting is not limited to plane waves. With the identity $\nabla^2\vec u=\nabla(\nabla\cdot\vec u)-\nabla\times(\nabla\times\vec u)$ the equation of motion becomes

$$
\rho\,\frac{\partial^2\vec u}{\partial t^2}=(\lambda+2\mu)\,\nabla(\nabla\cdot\vec u)-\mu\,\nabla\times(\nabla\times\vec u) .
$$

Take the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md). The divergence of a curl is zero, so $\Theta=\nabla\cdot\vec u$, the relative change of volume, obeys

$$
\frac{\partial^2\Theta}{\partial t^2}=v_P^2\,\nabla^2\Theta .
$$

Take instead the [curl](../../geometry/vector-and-tensor-calculus/curl.md). The curl of a gradient is zero, and $\vec w=\nabla\times\vec u$, twice the local rotation, has zero divergence, so $-\nabla\times(\nabla\times\vec w)=\nabla^2\vec w$ and

$$
\frac{\partial^2\vec w}{\partial t^2}=v_S^2\,\nabla^2\vec w .
$$

Both are [wave equations](../../differential-equations/partial-differential-equations/wave-equation.md). Changes of volume travel at $v_P$, rotations at $v_S$, and inside a homogeneous solid neither generates the other. They become coupled at a boundary, where a wave of one kind in general produces reflected and transmitted waves of both.

## The ratio of the speeds

From $G=Y/[2(1+\nu)]$ and $\lambda+2\mu=Y(1-\nu)/[(1+\nu)(1-2\nu)]$, the ratio depends on Poisson's ratio $\nu$ alone:

$$
\frac{v_P}{v_S}=\sqrt{\frac{\lambda+2\mu}{\mu}}=\sqrt{\frac{2-2\nu}{1-2\nu}} .
$$

It is $\sqrt2=1.41$ for $\nu=0$, $\sqrt3=1.73$ for $\nu=\tfrac14$, $2.08$ for $\nu=0.35$, and grows without limit as $\nu\to\tfrac12$. Since $K>0$ in a stable solid, $v_P^2>\tfrac43v_S^2$ always: the longitudinal wave arrives first.

Two related speeds must be kept apart. In a *thin rod*, with wavelength much greater than the diameter, the sides are free to contract, and the speed is $\sqrt{Y/\rho}$ (see [longitudinal waves](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md)). It lies between $v_S$ and $v_P$ in ordinary materials. In a plane wave in a large body, each piece is held by neighbours that move in the same way, which makes it stiffer.

## Energy carried by the wave

In a harmonic plane wave of amplitude $A$ and angular frequency $\omega$, the kinetic energy per unit volume is $\tfrac12\rho\,(\partial_tu)^2$. For the longitudinal wave the elastic energy is $\tfrac12(\lambda+2\mu)(\partial_su)^2$, and since $\partial_tu=-v\,\partial_su$ and $\rho v_P^2=\lambda+2\mu$, the two are equal at each point and time. The same holds for the transverse wave with $\mu$. The sum is $\rho(\partial_tu)^2$, whose average over a period is $\tfrac12\rho\omega^2A^2$. This energy moves with speed $v$, so the intensity in $\mathrm{W/m^2}$ is

$$
I=\tfrac12\,\rho\,v\,\omega^2A^2 .
$$

## Worked examples

**Ultrasound in steel.** With $Y=200\unit{GPa}$, $\nu=0.29$ and $\rho=7850\unit{kg/m^3}$, one has $G=77.5\unit{GPa}$ and $\lambda+2\mu=262\unit{GPa}$. Then

$$
v_P=\sqrt{\frac{2.62\times10^{11}}{7850}}=5.78\unit{km/s},\qquad v_S=\sqrt{\frac{7.75\times10^{10}}{7850}}=3.14\unit{km/s},
$$

and in a thin rod $\sqrt{Y/\rho}=5.05\unit{km/s}$. A longitudinal pulse sent into a plate $20\unit{mm}$ thick returns from the far face after $2\cdot0.020/5780=6.9\unit{\mu s}$, a transverse one after $12.7\unit{\mu s}$. Timing such echoes measures the thickness of a wall accessible only from one side. At $5\unit{MHz}$ the longitudinal wavelength is $v_P/f=1.2\unit{mm}$, and flaws much smaller than that are hard to see.

If the amplitude is $1.0\unit{nm}$, the points move at up to $\omega A=0.031\unit{m/s}$, tiny compared with the wave speed. The peak strain is $\omega A/v_P=5.4\times10^{-6}$, the peak stress $\rho v_P\,\omega A=1.4\unit{MPa}$, and the intensity $2.2\times10^4\unit{W/m^2}$.

**Moduli from two speeds.** Suppose that in a sample of density $7850\unit{kg/m^3}$ one measures $v_P=5900$ and $v_S=3200\unit{m/s}$. Then $G=\rho v_S^2=80.4\unit{GPa}$, $K=\rho(v_P^2-\tfrac43v_S^2)=166\unit{GPa}$. Solving the ratio for $\nu$ with $q=(v_P/v_S)^2=3.40$ gives $\nu=(q-2)/[2(q-1)]=0.292$ and $Y=2G(1+\nu)=208\unit{GPa}$. All elastic constants come from two times of flight and a weighing, without straining the sample appreciably. These are the *adiabatic* moduli, because heat has no time to flow at such frequencies.

## Checks

- **Dimensions.** $\mathrm{Pa/(kg/m^3)}=\mathrm{m^2/s^2}$.
- **Fluid limit.** With $G=0$, $v_S=0$ and $v_P=\sqrt{K/\rho}$: only sound is left.
- **Static limit.** Setting $\partial_t=0$ gives the equation of elastic equilibrium.

## Common mistakes and limits

- **Confusing the speed of the wave with that of the matter.** In the example they differ by a factor of nearly $2\times10^5$.
- **Using $\sqrt{Y/\rho}$ in a large body,** or $v_P$ in a thin rod.
- **Calling P waves "pure compression".** They change the shape too: a cube squeezed along one direction only becomes a flat box. That is why $G$ appears in $v_P$.
- **Applying two speeds to a crystal.** In an anisotropic solid the speeds depend on the direction, there are in general three, and the motion is not exactly longitudinal or transverse.
- **Forgetting losses.** Real solids absorb and scatter waves, the more so at high frequency. And when the wavelength approaches the distance between atoms, the continuum fails and the speed depends on the wavelength.

## Connections

This page combines the [balance equations](balance-equations.md) with the [elastic moduli](elastic-moduli.md). The page on [seismic waves](../../geophysics/solid-earth/seismic-waves.md) uses the two speeds to explore the Earth's interior. Near a free surface the two kinds combine into waves guided by it, *Rayleigh and Love waves*.
