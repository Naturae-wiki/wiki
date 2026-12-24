---
id: plasma-physics/magnetohydrodynamics/fluid-description-of-plasmas
title: "Fluid description of plasmas"
summary: "Averaging the kinetic equation over velocities gives fluid equations for the density, flow velocity and pressure of each species, closed by an assumption about the pressure."
prerequisites: []
tags: [plasma-physics, plasma, fluid-equations, moment-equations, two-fluid-model, closure, magnetohydrodynamics]
aliases: [descrizione fluida del plasma, modello a due fluidi, equazioni dei momenti]
references:
  - title: "Vlasov equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vlasov_equation"
    license: "CC-BY-SA-4.0"
    note: "Moment equations: density, flow velocity, pressure tensor as mass times velocity covariance; continuity and momentum equations; multifluid theory; Vlasov 1938."
  - title: "Plasma modeling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plasma_modeling"
    license: "CC-BY-SA-4.0"
    note: "Fluid models built from velocity moments of the Boltzmann or Vlasov equation; equations not closed without transport coefficients or an assumed distribution."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A plasma contains so many particles that following each of them is hopeless. The complete statistical description is the **distribution function** $f(\vec r,\vec v,t)$: the number of particles per unit volume of ordinary space and per unit volume of velocity space. It carries a great deal of information, most of which we rarely need. Often we only want to know, at each place and time, how many particles there are, how fast they move on average, and how strongly they push, which is the density, flow velocity and pressure that describe an ordinary fluid. The **fluid description** obtains equations for exactly these quantities by averaging the kinetic equation over velocity. Each species, electrons and each kind of ion, becomes a separate charged fluid, and the fluids interact through the electric and magnetic fields they create. The price of the simplification is that the equations never quite close on their own; one assumption about the pressure is needed to finish the job.

## The fluid variables

For one species, of mass $m$ and charge $q$, the fluid variables are **velocity moments** of $f$, integrals over all velocities:

$$
n = \int f\,\dd^3v, \qquad
n\vec u = \int \vec v\,f\,\dd^3v, \qquad
\mathsf P = m\int (\vec v-\vec u)(\vec v-\vec u)\,f\,\dd^3v .
$$

Here $n$ is the number density in $\mathrm{m^{-3}}$, $\vec u$ the mean (flow) velocity in $\mathrm{m/s}$, and $\mathsf P$ the **pressure tensor** in pascals, whose components $P_{ij}$ measure the flux of $i$-momentum in the $j$ direction carried by the random part $\vec w = \vec v-\vec u$ of the velocity. When the random motion is the same in every direction, $\mathsf P$ is $p$ times the identity, and for a Maxwellian distribution at temperature $T$ the scalar pressure is $p = nk_BT$, the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md), as in the kinetic calculation of [pressure from molecular motion](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md).

## The moment equations

The distribution function obeys the kinetic (Boltzmann) equation

$$
\frac{\partial f}{\partial t} + \vec v\cdot\nabla f + \frac{q}{m}\left(\vec E+\vec v\times\vec B\right)\cdot\nabla_v f = C(f),
$$

where $\nabla_v$ is the gradient with respect to velocity and $C(f)$ the rate of change due to collisions; with $C=0$ it is the Vlasov equation. Its first two moments give, exactly,

$$
\frac{\partial n}{\partial t} + \nabla\cdot(n\vec u) = 0,
$$

$$
mn\left(\frac{\partial\vec u}{\partial t} + (\vec u\cdot\nabla)\vec u\right) = qn\left(\vec E+\vec u\times\vec B\right) - \nabla\cdot\mathsf P + \vec R .
$$

The first is the **continuity equation**. The second is the **momentum equation**: mass density times acceleration following the flow (the material derivative of the [Eulerian description](../../continuum-mechanics/continuum-kinematics/lagrangian-and-eulerian-descriptions.md)) equals the Lorentz force on the fluid element, minus the pressure force, plus $\vec R$, the momentum per unit volume and time that collisions transfer from the other species (friction). Every term is a force per unit volume, in $\mathrm{N/m^3}$.

## Derivation

**Zeroth moment.** Integrate the kinetic equation over all velocities. The first term gives $\partial n/\partial t$. In the second, $\vec v$ does not depend on $\vec r$, so it is $\nabla\cdot\int\vec v f\,\dd^3v = \nabla\cdot(n\vec u)$. In the force term write $\vec a = (q/m)(\vec E+\vec v\times\vec B)$ and integrate by parts in velocity space, with $f\to0$ at infinite speed:

$$
\int \vec a\cdot\nabla_v f\,\dd^3v = -\int f\,\nabla_v\cdot\vec a\,\dd^3v = 0 ,
$$

because $\vec E$ does not depend on $\vec v$, and the $i$-th component of $\vec v\times\vec B$ does not contain $v_i$. Collisions neither create nor destroy particles, so $\int C\,\dd^3v = 0$. This leaves the continuity equation.

**First moment.** Multiply by $m\vec v$ and integrate. The time derivative gives $\partial(mn\vec u)/\partial t$. For the second term, split $\vec v = \vec u + \vec w$ and note $\int\vec w f\,\dd^3v = 0$ by the definition of $\vec u$:

$$
\nabla\cdot\int m\vec v\,\vec v\,f\,\dd^3v = \nabla\cdot\left(mn\vec u\,\vec u + \mathsf P\right).
$$

In the force term, integration by parts now hits the factor $v_j$ as well: $\int v_j\,a_i\,\partial f/\partial v_i\,\dd^3v = -\int f\,a_j\,\dd^3v$, so the term equals $-qn(\vec E+\vec u\times\vec B)$, the force averaged over the particles. The collision term gives $\vec R$, which vanishes for collisions of a species with itself because these conserve momentum. Altogether,

$$
\frac{\partial(mn\vec u)}{\partial t} + \nabla\cdot(mn\vec u\,\vec u) = qn(\vec E+\vec u\times\vec B) - \nabla\cdot\mathsf P + \vec R .
$$

Expanding the left side gives $m\vec u\,[\partial n/\partial t + \nabla\cdot(n\vec u)] + mn[\partial\vec u/\partial t + (\vec u\cdot\nabla)\vec u]$. The bracket is zero by continuity, which leaves the momentum equation in the form stated above.

## The closure problem

The equation for $n$ contains $\vec u$; the equation for $\vec u$ contains $\mathsf P$. Taking the next moment to get an equation for $\mathsf P$ brings in a third-order moment, the heat flux $\vec Q = \frac{m}{2}\int|\vec w|^2\vec w\,f\,\dd^3v$, and so on without end: each moment equation involves the next. To stop, one must express some moment in terms of the lower ones. This choice is the **closure**, and in a collisionless plasma it is the only assumption in the fluid description (with collisions, $\vec R$ needs a model too); the moment equations themselves follow from the kinetic equation with no approximation.

The usual closures take the pressure to be a scalar and relate it to the density along the flow:

- **isothermal**, $p = nk_BT$ with $T$ fixed, when heat conduction evens out temperature faster than the motion compresses the fluid;
- **adiabatic**, $p\,n^{-\gamma}$ constant following each fluid element, when heat flow is negligible, as in an [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md). Here $\gamma = (N+2)/N$ for compressions that heat $N$ degrees of freedom: $5/3$ for three-dimensional compression and $3$ for one-dimensional compression.

With a closure for each species, the fluid equations for electrons and ions, together with Maxwell's equations whose sources are the charge density $\sum qn$ and the current density $\sum qn\vec u$, form a closed set: the **two-fluid model**.

The figure shows what the averaging throws away. The two distributions have the same density, mean velocity and pressure, so fluid theory treats them as identical. One is a Maxwellian; the other is a pair of counter-streaming beams, a shape that can be unstable and evolve quite differently. Their difference first appears in the fourth moment.

![Two velocity distributions plotted against velocity in units of the thermal speed: a dashed Maxwellian peaked at zero, and a solid curve made of two beams at plus and minus 0.87 times the thermal speed. A table computed by the script shows that both have density 1, mean velocity 0 and pressure 1 in these units, while their fourth moments are 3 and 1.875.](../../../figures/plasma-physics/magnetohydrodynamics/same-moments-different-distributions.svg)

## Worked example: an edge with a density gradient

A plasma column has, at its edge, electron density $n = 1.0\times10^{18}\unit{m^{-3}}$ and electron temperature $10\unit{eV}$ ($k_BT = 1.6\times10^{-18}\unit{J}$), in a field $B = 0.10\unit{T}$ along the column axis. The density drops to near zero over $L = 1.0\unit{cm}$. Use the electron momentum equation with an isothermal, isotropic pressure, in a steady state, with no collisions.

- **Pressure and its gradient.** $p = nk_BT = 1.0\times10^{18}\times1.6\times10^{-18}\unit{Pa} = 1.6\unit{Pa}$, so $|\nabla p|\approx p/L = 1.6\times10^2\unit{Pa/m}$, pointing into the column.
- **Inertia is negligible.** With the flow speed found below, $mn\,u^2/L = 9.1\times10^{-31}\times10^{18}\times(10^4)^2/0.01\unit{N/m^3}\approx9\times10^{-3}\unit{N/m^3}$, some $2\times10^4$ times smaller than $|\nabla p|$. So the momentum equation reduces to a balance, $0 = qn(\vec E+\vec u\times\vec B) - \nabla p$.
- **Across the field.** Take $\vec E_\perp=0$. Crossing the balance with $\vec B$ and using $(\vec u\times\vec B)\times\vec B = -\vec u_\perp B^2$ gives $\vec u_\perp = -\nabla p\times\vec B/(qnB^2)$, the **diamagnetic drift**. Its size is $|\nabla p|/(enB) = 160/(1.6\times10^{-19}\times10^{18}\times0.10)\unit{m/s} = 1.0\times10^4\unit{m/s}$, around the column. It carries a current density $enu\approx1.6\times10^3\unit{A/m^2}$.
- **Along the field.** Along $\vec B$ the magnetic term drops out, and with $\vec E = -\nabla\phi$ the balance reads $en\nabla_\parallel\phi = k_BT\nabla_\parallel n$. Integrating gives $n = n_0\,e^{e\phi/k_BT}$, the Boltzmann relation: a tenfold drop in density along a field line needs a potential drop of $(k_BT/e)\ln10 = 23\unit{V}$.

The diamagnetic drift is a property of the fluid, not of the guiding centres: no individual particle drifts at this speed. It appears because, at a given point, more particles gyrating in one direction come from the dense side than from the thin side. The fluid picture captures this effect automatically.

## Checks

- **Neutral gas.** For $q=0$, $\vec R = 0$ and an isotropic pressure, the equations become the Euler equations of gas dynamics: continuity, and $mn\,\dd\vec u/\dd t = -\nabla p$.
- **Dimensions.** $mn\,\partial\vec u/\partial t$ is $\mathrm{kg\,m^{-3}\,m\,s^{-2}} = \mathrm{N/m^3}$; $qn\vec E$ is $\mathrm{C\,m^{-3}\,N\,C^{-1}} = \mathrm{N/m^3}$; $\nabla p$ is $\mathrm{Pa/m} = \mathrm{N/m^3}$.
- **Total particle number.** Integrating the continuity equation over a closed volume with no flow through its surface gives $\dd(\int n\,\dd V)/\dd t = 0$, by the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md).
- **Uniform plasma at rest.** With $\nabla p = 0$, $\vec u = 0$ and $\vec E = 0$ every term vanishes, as it should.

## Common mistakes

- **"The fluid equations are an approximation from the start."** Continuity and momentum balance are exact moments of the kinetic equation. Only the closure, and a model for $\vec R$ when collisions matter, are approximate.
- **Treating $\vec u$ as the velocity of each particle.** It is an average. Individual particles move at thermal speeds that can be far larger than $\vec u$.
- **Assuming isotropic pressure in a strong field.** Gyration couples the two directions across $\vec B$ but not the direction along it, so in a collisionless magnetized plasma the pressures along and across the field can differ.
- **Using one $\gamma$ for every wave.** The right closure depends on the dimensionality of the compression and on how fast heat can flow; electron waves often need $\gamma = 3$, slow ion waves isothermal electrons.
- **Expecting kinetic effects.** Processes that depend on the shape of $f$, such as the resonant exchange of energy between waves and particles moving at the wave speed, are lost when only a few moments are kept.

## Connections

The fluid description uses the ideas of [the plasma state](../basic-concepts/plasma-state.md), in particular quasi-neutrality and the [Debye length](../basic-concepts/debye-length.md), whose Boltzmann factor reappears in the worked example. It complements *single-particle motion in fields*: the drifts of guiding centres and the drifts of the fluid agree for the E cross B drift but differ for pressure gradients, as shown above. The two-fluid equations give the dispersion of *Langmuir waves*, with the electron fluid alone, and of ion acoustic waves. The next page, *MHD equations*, adds the electron and ion equations into a single conducting fluid and simplifies Maxwell's equations for slow, large-scale motions.
