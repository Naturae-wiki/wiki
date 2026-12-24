---
id: plasma-physics/kinetic-theory-of-plasmas/vlasov-equation
title: Vlasov equation
summary: The collisionless kinetic equation for the particle distribution function in phase space under self-consistent fields.
prerequisites: []
tags: [plasma-physics, kinetic-theory, distribution-function, phase-space, collisionless]
aliases: [equazione di Vlasov]
references:
  - title: Vlasov equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vlasov_equation
    license: CC-BY-SA-4.0
    note: Checked Vlasov's 1938 proposal and his reasons for dropping pair collisions, the Vlasov-Maxwell and Vlasov-Poisson systems, the moment equations and the use for dark matter.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A plasma contains so many charged particles that following each one is hopeless, yet a fluid description throws away too much: it cannot say how many particles move fast and how many slow, which is often what matters. Kinetic theory keeps that information in a *distribution function* $f(\vec r, \vec v, t)$, the density of particles in the six-dimensional space of positions and velocities. The Vlasov equation, proposed by Anatoly Vlasov in 1938, says how $f$ evolves when particles feel only the smooth electric and magnetic fields produced by all the others together, and no individual collisions. It is the starting point for almost all of plasma kinetic theory, including Landau damping, and, with gravity in place of electromagnetism, for the dynamics of galaxies.

## The idea in words

Imagine the particles as a fluid flowing through phase space: each one moves in position because it has a velocity, and moves in velocity because a force acts on it. Without collisions, no particle ever jumps suddenly to a different velocity; each one slides smoothly along its own orbit. The Vlasov equation states the simplest possible fact about such a flow: if you ride along with a particle, the density of particles around you in phase space stays constant. A blob of phase-space fluid can be stretched, sheared and folded into thin filaments, but its density never changes.

The forces come from the plasma itself. The charges and currents of all particles, found by adding up $f$ over velocities, produce electric and magnetic fields through Maxwell's equations, and those fields push the particles. This loop, particles making fields and fields steering particles, is what *self-consistent* means. Collisions can be left out because in a plasma each particle feels the combined pull of a great many distant charges far more than the occasional close encounter with one, as the condition of many particles per Debye sphere on the [plasma state](../basic-concepts/plasma-state.md) page expresses.

## Precise statement

For each species $s$ (electrons, each kind of ion) with charge $q_s$ and mass $m_s$, the distribution function $f_s(\vec r, \vec v, t)$, in units of $\mathrm{s^3\,m^{-6}}$, obeys

$$
\frac{\partial f_s}{\partial t} + \vec v\cdot\nabla_{\vec r} f_s + \frac{q_s}{m_s}\left(\vec E + \vec v\times\vec B\right)\cdot\nabla_{\vec v} f_s = 0 .
$$

The fields are those of Maxwell's equations with charge and current densities

$$
\rho = \sum_s q_s\int f_s\,\dd^3v,\qquad \vec J = \sum_s q_s\int \vec v\,f_s\,\dd^3v .
$$

Together these form the **Vlasov–Maxwell system**. When magnetic effects are negligible and motions are slow, $\vec B = 0$ and $\vec E = -\nabla\phi$ with $\nabla^2\phi = -\rho/\varepsilon_0$, the [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md): this is the **Vlasov–Poisson system**. The number density and mean velocity are the velocity moments $n_s = \int f_s\,\dd^3v$ and $n_s\vec u_s = \int \vec v f_s\,\dd^3v$.

## Where it comes from

**Particles are conserved in phase space.** Write $z = (\vec r, \vec v)$ for a point in phase space and $\dot z = (\vec v, \vec a)$ for its velocity there, with $\vec a = (q/m)(\vec E + \vec v\times\vec B)$. With no collisions, particles are neither created nor destroyed and cannot jump, so $f$ obeys a continuity equation in six dimensions, just as the density of an ordinary fluid does in three:

$$
\frac{\partial f}{\partial t} + \nabla_z\cdot\left(f\,\dot z\right) = 0 .
$$

**The phase-space flow is incompressible.** Expand the divergence: $\nabla_z\cdot(f\dot z) = \dot z\cdot\nabla_z f + f\,\nabla_z\cdot\dot z$. The divergence of the flow has two parts. In position, $\nabla_{\vec r}\cdot\vec v = 0$, because $\vec r$ and $\vec v$ are independent coordinates of phase space. In velocity, $\nabla_{\vec v}\cdot\vec E = 0$ because $\vec E$ does not depend on $\vec v$, and $\nabla_{\vec v}\cdot(\vec v\times\vec B) = \vec B\cdot(\nabla_{\vec v}\times\vec v) = 0$. So $\nabla_z\cdot\dot z = 0$ and

$$
\frac{\partial f}{\partial t} + \vec v\cdot\nabla_{\vec r} f + \vec a\cdot\nabla_{\vec v} f = \frac{\dd f}{\dd t}\bigg|_\text{orbit} = 0 .
$$

This is the Vlasov equation, and also [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md) applied to one particle's [phase space](../../mechanics/nonlinear-dynamics-and-chaos/phase-space.md), with the smoothed fields standing in for the forces of all the other particles.

**Fluid equations as moments.** Integrate the Vlasov equation over all velocities. The first term gives $\partial n/\partial t$, the second $\nabla\cdot(n\vec u)$. In the third, integrate by parts in $\vec v$: since $f \to 0$ at large speeds and $\nabla_{\vec v}\cdot\vec a = 0$, it vanishes. The result is the continuity equation $\partial n/\partial t + \nabla\cdot(n\vec u) = 0$, with no assumption about the shape of $f$. Multiplying by $m\vec v$ before integrating gives the momentum equation with the pressure tensor; each moment equation brings in the next higher moment, which is why fluid models need a closure.

## Worked example: free streaming and phase mixing

Switch off all forces and give a gas of electrons a small density ripple:

$$
f(x, v, 0) = n_0\,g(v)\left[1 + \varepsilon\cos kx\right],\qquad g(v) = \frac{e^{-v^2/(2v_t^2)}}{\sqrt{2\pi}\,v_t},
$$

where $g$ is the one-dimensional [Maxwell distribution](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) with thermal speed $v_t = \sqrt{k_BT/m}$. With $\vec a = 0$ the Vlasov equation is $\partial_t f + v\,\partial_x f = 0$, solved by $f(x, v, t) = f(x - vt, v, 0)$: each particle keeps its velocity and the pattern at velocity $v$ simply slides by $vt$. The density is the velocity integral,

$$
n(x, t) = n_0\left[1 + \varepsilon\int g(v)\cos k(x - vt)\,\dd v\right] = n_0\left[1 + \varepsilon\,e^{-(kv_tt)^2/2}\cos kx\right],
$$

using $\int g(v)\cos(kvt)\,\dd v = e^{-k^2v_t^2t^2/2}$ for a Gaussian and $\int g(v)\sin(kvt)\,\dd v = 0$ by symmetry.

**Numbers.** Take the glow-discharge electrons of the [plasma state](../basic-concepts/plasma-state.md) page, $T_e = 3\times10^4\unit{K}$, so

$$
v_t = \sqrt{\frac{1.38\times10^{-23}\times3\times10^4}{9.11\times10^{-31}}}\unit{m/s} = 6.7\times10^5\unit{m/s},
$$

and a ripple of wavelength $1\unit{mm}$, $k = 6.3\times10^3\unit{m^{-1}}$. Then $kv_t = 4.2\times10^9\unit{s^{-1}}$, and the density ripple falls to $1\%$ of its initial size when $kv_tt = \sqrt{2\ln100} = 3.0$, after $0.72\unit{ns}$.

![Left: lines where the ripple in the distribution function is zero, in the plane of position kx and velocity v/v_t, at the start (dashed, vertical) and when k v_t t = 3 (solid, sheared). Right: the amplitude of the density ripple, the velocity average of the pattern, which falls as exp(−(k v_t t)²/2)](../../../figures/plasma-physics/kinetic-theory-of-plasmas/free-streaming-phase-mixing.svg)

The figure shows what happened. The distribution function has not decayed at all: it is the same ripple, sheared into ever thinner tilted stripes, repeating every $2\pi/(kt)$ in velocity. Averaging over velocity, as any density measurement does, sees fast and slow particles at opposite phases and finds almost nothing. This *phase mixing* is reversible; with self-consistent fields switched on, the same mechanism turns into Landau damping. Here it competes with the plasma frequency $\omega_{pe} = 5.6\times10^9\unit{s^{-1}}$, which is comparable to $kv_t$, so in a real plasma the fields cannot be neglected for this ripple.

## Checks

- **Units.** $f$ times $\dd^3r\,\dd^3v$ is a number, so $f$ has units $\mathrm{m^{-3}(m/s)^{-3}} = \mathrm{s^3\,m^{-6}}$. Every term of the equation then has units of $f$ per second: $\vec v\cdot\nabla_{\vec r}$ is $(\mathrm{m/s})/\mathrm{m}$, and $(q/m)E\,\partial_v$ is $(\mathrm{m/s^2})/(\mathrm{m/s})$.
- **Free streaming solves it.** For $f = F(x - vt, v)$, $\partial_t f = -vF'$ and $v\,\partial_x f = vF'$, which cancel.
- **Equilibria.** A uniform Maxwellian with $\vec E = \vec B = 0$ gives zero for every term, as does any function of the particle energy in a static potential, since energy is constant along orbits.
- **No entropy growth.** Because $f$ is constant along incompressible orbits, $\int G(f)\,\dd^3r\,\dd^3v$ is conserved for any function $G$, including the entropy $-\int f\ln f$. The decay in the example is in a moment, not in $f$.

## Common mistakes

- **Calling it the Boltzmann equation.** The Boltzmann equation adds a collision term on the right that makes entropy grow and drives $f$ towards a Maxwellian. The Vlasov equation has none, and Vlasov argued that pairwise collision integrals diverge for Coulomb forces anyway; how collisions are added back is the subject of *Coulomb collisions*.
- **Using the fields of individual particles.** $\vec E$ and $\vec B$ are the smooth averages produced by $f$; the fluctuating fields of nearby particles are exactly what the collision term would describe.
- **Reading damping as dissipation.** Phase mixing and Landau damping lose no energy to heat; the information moves into ever finer structure in velocity, until weak collisions finally erase it.
- **Forgetting the limits.** The equation needs many particles per Debye sphere and times shorter than the collision time. Over long times, or in cold dense plasmas, collisions cannot be neglected.

## Connections

The Vlasov equation applies [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md) to the plasma described on the [plasma state](../basic-concepts/plasma-state.md) page, with fields from Maxwell's equations or the [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). *Landau damping* solves the Vlasov–Poisson system for a small wave and shows how phase mixing damps it without collisions. *Coulomb collisions* supplies the term the Vlasov equation leaves out. The same equation with Newtonian gravity, often called the collisionless Boltzmann equation, describes stars in galaxies and the dark matter around them.
