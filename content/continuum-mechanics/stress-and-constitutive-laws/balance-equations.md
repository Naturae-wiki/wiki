---
id: continuum-mechanics/stress-and-constitutive-laws/balance-equations
title: "Balance equations"
summary: "Conservation of mass, momentum and energy written for a continuum, with Cauchy's equation of motion."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/stress-tensor]
tags: [continuum-mechanics, conservation-laws, momentum, energy, stress]
aliases: [equazioni di bilancio, equazioni di Cauchy del moto, equazioni indefinite di equilibrio]
references:
  - title: "Notes on rate equations in nonlinear continuum mechanics"
    author: "Daniel Aubram"
    url: "https://arxiv.org/abs/1709.10048"
    license: "CC-BY-4.0"
    note: "Definitions 2.23 and 5.1, Theorem 2.2: mass conservation, momentum balance with the divergence of the stress and body force per unit mass, symmetric stress. Energy balance not covered."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Three facts from mechanics and thermodynamics hold for every piece of matter: its mass does not change, its momentum changes at a rate equal to the total force on it, and its energy changes only by work done on it and heat supplied to it. For a continuum these facts must hold for *every* piece, however small, inside the body. That requirement turns them into differential equations valid at each point, the **balance equations**.

They are the same for water, steel, honey and air. What makes these materials behave differently enters elsewhere, in the laws that say how stress and heat flux depend on the motion and the temperature. The balance equations are the frame; the material law is what one puts in it.

## The common pattern

Draw an imaginary region $V$, fixed in space, with closed surface $S$ and outward unit normal $\vec n$. For any quantity carried by matter,

$$
\text{rate of increase in }V=\text{net inflow with the matter}+\text{supply through }S+\text{supply inside }V .
$$

Let $\rho(\vec x,t)$ be the density, in $\mathrm{kg/m^3}$, and $\vec v(\vec x,t)$ the velocity, both in the [Eulerian description](../continuum-kinematics/lagrangian-and-eulerian-descriptions.md). Let $f$ be the amount of the quantity per unit mass. The mass that leaves through the surface element $\dd A$ in unit time is $\rho\,\vec v\cdot\vec n\,\dd A$ and carries $f$ with it. The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns surface terms into volume terms. The region is arbitrary and the fields are assumed to be smooth, so the integrands must agree at every point.

A repeated index is summed from 1 to 3, and $\partial_j$ stands for $\partial/\partial x_j$. The left side of every balance then has the form $\partial_t(\rho f)+\partial_j(\rho fv_j)$.

## Mass

For mass $f=1$, and there is no supply:

$$
\frac{\partial\rho}{\partial t}+\partial_j(\rho v_j)=0 .
$$

This is the *continuity equation* of fluid dynamics. It gives a simplification used twice below. For any $f$, expand the derivatives of the products:

$$
\partial_t(\rho f)+\partial_j(\rho fv_j)=f\underbrace{\left[\partial_t\rho+\partial_j(\rho v_j)\right]}_{=\,0}+\rho\left(\partial_tf+v_j\,\partial_jf\right)=\rho\,\frac{Df}{Dt},
$$

where $D/Dt=\partial_t+v_j\partial_j$ is the material derivative, the rate of change seen by someone who moves with the matter.

## Momentum: Cauchy's equation of motion

For the $i$-th component of momentum $f=v_i$. Two forces act on the matter in $V$. The surroundings pull on the surface with the traction $t_i=\sigma_{ij}n_j$ given by the [stress tensor](stress-tensor.md), and a body force $\vec b$ per unit mass, such as gravity, acts on the interior. So

$$
\frac{\dd}{\dd t}\int_V\rho v_i\,\dd V=-\oint_S\rho v_iv_jn_j\,\dd A+\oint_S\sigma_{ij}n_j\,\dd A+\int_V\rho b_i\,\dd V .
$$

Applying the divergence theorem to both surface integrals and dropping the integral sign,

$$
\partial_t(\rho v_i)+\partial_j(\rho v_iv_j)=\partial_j\sigma_{ij}+\rho b_i ,
$$

and by the identity above

$$
\rho\,\frac{Dv_i}{Dt}=\partial_j\sigma_{ij}+\rho\,b_i .
$$

This is **Cauchy's equation of motion**, Newton's second law per unit volume. On the left is mass times acceleration, on the right the net force. A *uniform* stress, however large, gives no net force on an interior element, because opposite faces are pulled equally. Stress accelerates matter only where it varies from point to point.

If nothing accelerates, what remains are the **equilibrium equations** $\partial_j\sigma_{ij}+\rho b_i=0$. Where the body ends, the stress must match the traction applied from outside: $\sigma_{ij}n_j=t_i^{\text{ext}}$, and in particular $\sigma_{ij}n_j=0$ on a free surface.

The balance of *angular* momentum gives nothing new to solve. For a material without internal torques it reduces to the symmetry $\sigma_{ij}=\sigma_{ji}$ found on the previous page.

## Energy

Let $e$ be the internal energy per unit mass, in $\mathrm{J/kg}$. The total energy per unit mass is $f=e+\tfrac12v^2$. Energy enters $V$ through the work of the tractions, at the rate $t_iv_i=\sigma_{ij}v_in_j$ per unit area; through the work of body forces, $\rho b_iv_i$ per unit volume; and as heat. The heat flux $\vec q$, in $\mathrm{W/m^2}$, carries out $\vec q\cdot\vec n$ per unit area. A source $r$, in $\mathrm{W/kg}$, allows for heat released inside, for example by absorbed radiation. Therefore

$$
\rho\,\frac{D}{Dt}\left(e+\tfrac12v^2\right)=\partial_j(\sigma_{ij}v_i)+\rho b_iv_i-\partial_jq_j+\rho r .
$$

Now separate the energy of motion from the internal energy. Multiply Cauchy's equation by $v_i$ and sum over $i$. Since $v_iDv_i/Dt=D(\tfrac12v^2)/Dt$,

$$
\rho\,\frac{D}{Dt}\left(\tfrac12v^2\right)=v_i\,\partial_j\sigma_{ij}+\rho b_iv_i .
$$

Subtract this from the total. The body-force terms cancel, and $\partial_j(\sigma_{ij}v_i)-v_i\partial_j\sigma_{ij}=\sigma_{ij}\,\partial_jv_i$. Because $\sigma$ is symmetric, only the symmetric part of the velocity gradient survives in the sum, the **rate of deformation** $d_{ij}=\tfrac12(\partial_jv_i+\partial_iv_j)$. The result is

$$
\rho\,\frac{De}{Dt}=\sigma_{ij}\,d_{ij}-\nabla\cdot\vec q+\rho\,r .
$$

This is the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md) at a point. The term $\sigma_{ij}d_{ij}$, the **stress power**, is the rate at which internal forces do work in deforming the matter, per unit volume. In a purely elastic solid it is stored and can be recovered; in a viscous fluid the part due to friction becomes heat. A rigid motion has $d_{ij}=0$ and no stress power, even if the stress is large.

## Worked example 1: one equation, four rods

A vertical steel rod has length $L=100\unit{m}$ and density $\rho=7850\unit{kg/m^3}$. Let $x$ measure height from the bottom, and assume that the only stress is the axial $\sigma(x)$, uniform over the section, and that the whole rod has the acceleration $a$ upwards. Cauchy's equation with $b=-g$ is

$$
\rho a=\frac{\dd\sigma}{\dd x}-\rho g\qquad\Rightarrow\qquad\sigma(x)=\rho(g+a)\,x+C .
$$

The constant comes from the end that is free.

- **Hanging from the top, at rest.** $\sigma(0)=0$, so $C=0$. At the top $\sigma=7850\cdot9.81\cdot100=7.70\unit{MPa}$, in tension. With a section of $1\unit{cm^2}$ the force there is $770\unit{N}$, which is the weight of the rod.
- **Lifted from the top with $a=2.0\unit{m/s^2}$.** The stress at the top rises to $9.27\unit{MPa}$.
- **In free fall.** $a=-g$, so $\sigma=0$ everywhere: weight acts on every element, but no element has to hold up another.
- **Standing on the ground.** Now the free end is the top, $\sigma(L)=0$, so $\sigma=-\rho g(L-x)$: compression, greatest at the base. (A real rod this long and thin would need side supports, or it would buckle.)

![Axial stress against height in a steel rod 100 m long, for the four cases of the example. Hanging at rest and lifted, the rod is in tension that grows from zero at its free lower end; in free fall there is no stress; standing on the ground it is compressed, most of all at the base. The slope of each line is the density times the sum of g and the acceleration](../../../figures/continuum-mechanics/stress-and-constitutive-laws/rod-axial-stress-cases.svg)

A hanging rod breaks under its own weight when $\rho gL$ reaches the tensile strength. For a steel with a strength of $400\unit{MPa}$ that is a length of about $5.2\unit{km}$, whatever the section.

## Worked example 2: friction in an oil film

Oil of viscosity $\eta=0.10\unit{Pa\,s}$ fills a gap of $0.10\unit{mm}$ between a fixed plate and one sliding at $5.0\unit{m/s}$. The velocity grows linearly across the gap, so $\partial_2v_1=5.0/(1.0\times10^{-4})=5.0\times10^4\unit{s^{-1}}$ and the shear stress is $\sigma_{12}=\eta\,\partial_2v_1=5.0\unit{kPa}$. The stress is uniform and there is no acceleration, so Cauchy's equation is satisfied without a pressure gradient. The stress power is

$$
\sigma_{ij}d_{ij}=2\sigma_{12}d_{12}=\sigma_{12}\,\partial_2v_1=5.0\times10^3\cdot5.0\times10^4=2.5\times10^8\unit{W/m^3}.
$$

As a check, the hand that moves the plate supplies $5.0\unit{kPa}\times5.0\unit{m/s}=25\unit{kW}$ per square metre, and so does the stress power times the thickness, $2.5\times10^8\times10^{-4}=2.5\times10^4\unit{W/m^2}$. If no heat left the film, oil with $\rho=870\unit{kg/m^3}$ and specific heat $1900\unit{J/(kg\,K)}$ would warm at $2.5\times10^8/(870\cdot1900)\approx150\unit{K/s}$. Bearings need cooling.

## Checks

- **Dimensions.** $\partial_j\sigma_{ij}$ is $\mathrm{Pa/m}=\mathrm{N/m^3}$, like $\rho\vec b$ and $\rho\,D\vec v/Dt$. $\sigma_{ij}d_{ij}$ is $\mathrm{Pa/s}=\mathrm{W/m^3}$, like $\nabla\cdot\vec q$.
- **Fluid at rest.** With $\sigma_{ij}=-p\,\delta_{ij}$, $\partial_j\sigma_{ij}=-\partial_ip$ and equilibrium gives $\nabla p=\rho\vec g$, the law of *hydrostatic pressure*. If the same fluid moves, one gets the equation of motion of an ideal fluid.
- **Solid at rest.** With $\vec v=0$ and $e=cT$ up to a constant, the energy equation becomes $\rho c\,\partial_tT=-\nabla\cdot\vec q+\rho r$, the starting point of the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md).

## Common mistakes and limits

- **Taking the stress itself as the force.** The force per unit volume is the divergence $\partial_j\sigma_{ij}$, not $\sigma_{ij}$.
- **Writing $\partial\vec v/\partial t$ for the acceleration.** The advective part $v_j\partial_jv_i$ is negligible only when displacements and velocity gradients are small, as in linear elasticity.
- **Trying to solve them alone.** They are five equations (one for mass, three for momentum, one for energy) for fourteen unknown fields: $\rho$, three of $\vec v$, six of $\sigma$, $e$ and three of $\vec q$. Laws specific to the material must supply the rest.
- **Using them across a discontinuity.** At a shock front or an interface the derivatives do not exist. There one goes back to the integral form, which remains valid and gives jump conditions.

The equations as written are non-relativistic and treat matter as continuous. They also leave out electromagnetic forces, which can be added to $\vec b$, and to the energy balance as a source.

## Connections

These equations start from the [stress tensor](stress-tensor.md) and need a material law to be closed. With *Hooke's law* they give the equations of elasticity and, from the inertia term, *elastic waves*. With a pressure and a viscous stress they give the equations of fluid dynamics.
