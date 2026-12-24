---
id: statistical-mechanics/kinetic-theory/boltzmann-equation
title: Boltzmann equation
summary: The equation for the evolution of the one-particle distribution function under free streaming and collisions.
prerequisites: [statistical-mechanics/kinetic-theory/maxwell-boltzmann-distribution]
tags: [statistical-mechanics, kinetic-theory, collision-integral, molecular-chaos]
aliases: [equazione di Boltzmann, equazione del trasporto di Boltzmann]
references:
  - title: Boltzmann equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Boltzmann_equation
    license: CC-BY-SA-4.0
    note: Checked the 1872 date, the meaning of f, the molecular chaos assumption, the conservation laws, the 1954 BGK model and the restriction to binary collisions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Maxwell-Boltzmann distribution describes a gas in equilibrium. Most interesting gases are not in equilibrium: wind blows, heat flows, a shock wave passes. The Boltzmann equation, published in 1872, describes how the distribution of molecular positions and velocities changes in time. It connects the mechanics of a single collision to the flow of the whole gas. This page derives the equation for a dilute gas, states the assumptions behind it, and follows two colliding streams of argon as they become one warm gas.

## The idea in words

Give every molecule a dot in a six-dimensional space with three axes for position and three for velocity. The gas is a cloud of dots. Two things move them. Between collisions a dot drifts smoothly: its position changes because it has a velocity, and its velocity changes if a force such as gravity acts. In a collision two molecules at almost the same place suddenly exchange momentum, so two dots jump to new velocities without changing position.

The Boltzmann equation is the balance sheet of a small cell of this space. The number of dots in the cell changes because dots stream in and out, because collisions knock some out, and because collisions elsewhere in velocity space throw some in.

## Precise statement

The **one-particle distribution function** $f(\vec r,\vec v,t)$ is defined so that $f\,\dd^3r\,\dd^3v$ is the expected number of molecules in the volume $\dd^3r$ around $\vec r$ with velocity in $\dd^3v$ around $\vec v$, at time $t$. Its units are $\mathrm{s^3/m^6}$. Integrating over velocity gives the number density $n(\vec r,t) = \int f\,\dd^3v$. For identical molecules of mass $m$ without internal motion, subject to an external force $\vec F(\vec r)$, the Boltzmann equation is

$$
\frac{\partial f}{\partial t} + \vec v\cdot\nabla_{\vec r}f + \frac{\vec F}{m}\cdot\nabla_{\vec v}f = C[f]
$$

$$
C[f] = \int\dd^3v_1\int\dd\Omega\;g\,\sigma(g,\chi)\,\big(f'f_1'-ff_1\big)
$$

The symbols in the **collision integral** $C[f]$ are:

- $\vec v$ and $\vec v_1$ are the velocities of two partners before a collision, $\vec v'$ and $\vec v_1'$ those after it. The subscripts and primes on $f$ show the velocity at which it is evaluated: $f_1' = f(\vec r,\vec v_1',t)$, and so on.
- $g = |\vec v-\vec v_1|$ is the relative speed.
- $\sigma(g,\chi)$ is the differential [cross-section](../../particle-physics/overview/cross-sections.md) in $\mathrm{m^2}$ per steradian, for deflection of the relative velocity by the angle $\chi$ into the solid angle $\dd\Omega$. Hard spheres of diameter $d$ have $\sigma = d^2/4$, independent of direction, and total cross-section $\pi d^2$.

## The geometry of a collision

An elastic collision conserves momentum and energy. The centre-of-mass velocity $\vec V = (\vec v+\vec v_1)/2$ is unchanged, and so is the relative speed $g$; only the direction of the relative velocity turns. Therefore

$$
\vec v' = \vec V+\tfrac12g\,\vers n,\qquad \vec v_1' = \vec V-\tfrac12g\,\vers n
$$

with $\vers n$ a unit vector. In velocity space the four velocities lie on a sphere of diameter $g$ centred on $\vec V$, as in the left panel of the figure. The molecular forces decide only how likely each direction $\vers n$ is.

![Left: velocities before (circles, solid) and after (squares, dashed) an elastic collision are opposite ends of two diameters of one sphere centred on the centre-of-mass velocity V; χ is the deflection angle. Right: distribution of the x velocity of argon starting as two opposite beams (dashed), after one mean free time τ (dotted) and after five (circles), compared with the Maxwell distribution at 244 K (solid)](../../../figures/statistical-mechanics/kinetic-theory/boltzmann-collisions.svg)

## Derivation

**Streaming.** Without collisions every molecule follows its orbit, and the density of dots is constant along it, by the same reasoning as in [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md). After $\dd t$ the dots at $(\vec r,\vec v)$ are at $(\vec r+\vec v\,\dd t,\ \vec v+\vec F\,\dd t/m)$, and the volume they fill is unchanged. Setting $f$ equal at the two points and expanding to first order in $\dd t$ gives the left-hand side equal to zero. Kept on its own, with self-consistent fields for $\vec F$, this is the [Vlasov equation](../../plasma-physics/kinetic-theory-of-plasmas/vlasov-equation.md). Collisions change the number of dots along the orbit at the rate $C[f]$.

**Loss.** A molecule of velocity $\vec v$ sees partners of velocity $\vec v_1$ arrive with flux $g\,f_1\,\dd^3v_1$. Those deflected into $\dd\Omega$ pass through an area $\sigma\,\dd\Omega$. The number of such collisions per unit time, volume and $\dd^3v$ is $f\,f_1\,g\,\sigma\,\dd\Omega\,\dd^3v_1$, and each removes a molecule from the cell at $\vec v$.

The product $f f_1$ is an assumption. It says that two molecules about to collide are statistically independent, so that the density of pairs is the product of the densities. Boltzmann's *Stosszahlansatz*, now called **molecular chaos**, is plausible in a dilute gas, where partners normally come from distant regions.

**Gain.** Molecules arrive at $\vec v$ from collisions in which a pair $(\vec v',\vec v_1')$ turns into $(\vec v,\vec v_1)$. Their rate is $f'f_1'\,g'\,\sigma'\,\dd\Omega'\,\dd^3v'\,\dd^3v_1'$. Three facts turn this into the variables used for the loss:

1. $g' = g$, by energy conservation.
2. $\sigma' = \sigma$. The laws of mechanics are unchanged by reversing time and by reflecting space, so for a central force the collision and its inverse, which have the same $g$ and $\chi$, are equally likely.
3. $\dd\Omega'\,\dd^3v'\,\dd^3v_1' = \dd\Omega\,\dd^3v\,\dd^3v_1$. The change from $(\vec v,\vec v_1)$ to $(\vec V,\vec g)$ has unit Jacobian. In spherical coordinates $\dd^3g = g^2\,\dd g\,\dd\Omega_g$, and exchanging the initial and final directions of $\vec g$ leaves $\dd^3V\,g^2\,\dd g\,\dd\Omega_g\,\dd\Omega$ unchanged.

The gain is $f'f_1'\,g\,\sigma\,\dd\Omega\,\dd^3v_1$ per unit $\dd^3v$. Subtracting the loss and integrating over $\vec v_1$ and $\Omega$ gives $C[f]$.

## Conservation laws and equilibrium

Multiply $C[f]$ by a function $\psi(\vec v)$ and integrate over $\vec v$. Exchanging the partners, and exchanging the collision with its inverse, leaves the measure $g\,\sigma\,\dd\Omega\,\dd^3v\,\dd^3v_1$ unchanged. Averaging the four equivalent expressions gives

$$
\int\psi\,C[f]\,\dd^3v = \frac14\int\!\!\int\!\!\int(\psi+\psi_1-\psi'-\psi_1')\,(f'f_1'-ff_1)\,g\,\sigma\,\dd\Omega\,\dd^3v\,\dd^3v_1
$$

The result vanishes if $\psi+\psi_1 = \psi'+\psi_1'$ in every collision. Such **collision invariants** are $1$, $m\vec v$ and $\tfrac12mv^2$. Collisions therefore do not change the local number, momentum or energy, and the velocity moments of the equation are the balance equations of fluid mechanics.

For a Maxwellian $f = n(m/2\pi k_\text{B}T)^{3/2}e^{-mv^2/2k_\text{B}T}$, with $k_\text{B}$ the Boltzmann constant and $T$ the temperature, energy conservation makes $f'f_1' = ff_1$. Then $C[f] = 0$ through **detailed balance**: each collision is as frequent as its inverse.

## Worked example: two streams of argon

Fill a region uniformly with two equal streams of argon ($m = 6.634\times10^{-26}\unit{kg}$), each at $T_0 = 100\unit K$, with mean velocities $+u$ and $-u$ along $x$, where $u = 300\unit{m/s}$. No force acts and nothing depends on position, so $\partial f/\partial t = C[f]$.

**Final state.** The conserved quantities fix it without solving anything. The mean momentum is zero. The energy per atom is $\tfrac32k_\text{B}T_0+\tfrac12mu^2$, and it must equal $\tfrac32k_\text{B}T$:

$$
T = T_0+\frac{mu^2}{3k_\text{B}} = 100\unit K+\frac{6.634\times10^{-26}\times300^2}{3\times1.381\times10^{-23}}\unit K = 244\unit K
$$

**Time scale.** With hard spheres of $d = 0.366\unit{nm}$ and $n = 1.0\times10^{25}\unit{m^{-3}}$, the mean speed at $244\unit K$ is $\bar v = 360\unit{m/s}$, and the mean free time is $\tau = 1/(\sqrt2\,n\pi d^2\bar v) = 0.47\unit{ns}$.

**Evolution.** The right panel shows a Monte Carlo solution for hard spheres. The two peaks are still visible after one mean free time and have merged after five. The energy of motion along $x$ initially exceeds that along $y$ or $z$; in the simulation the excess falls to $46\%$ of its initial value after $\tau$ and to $2.5\%$ after $5\tau$. A few collisions per atom are enough.

## Checks

**Dimensions.** $\partial f/\partial t$ is $\mathrm{s^3m^{-6}}$ per second. On the right, $\dd^3v_1\,g\,\sigma\,f^2$ gives $(\mathrm{m/s})^3(\mathrm{m/s})\,\mathrm{m^2}\,(\mathrm{s^3m^{-6}})^2 = \mathrm{s^2\,m^{-6}}$, the same.

**Gas in a potential.** For $\vec F = -\nabla U$, the function $f\propto e^{-(mv^2/2+U)/k_\text{B}T}$ makes the streaming terms cancel, since $\vec v\cdot\nabla_{\vec r}f = -\vec v\cdot\nabla U\,f/k_\text{B}T$ and $(\vec F/m)\cdot\nabla_{\vec v}f = +\nabla U\cdot\vec v\,f/k_\text{B}T$. The collision integral vanishes too. This is the canonical distribution.

**No collisions.** For $\sigma\to0$ and $\vec F = 0$ the solution is $f(\vec r-\vec vt,\vec v,0)$, free flight.

## Common mistakes and limits

- **Reading $f$ as the phase-space density of the whole gas.** $f$ lives in six dimensions. The density of the full system lives in $6N$ dimensions, for $N$ molecules, and obeys the exact, reversible Liouville equation.
- **Forgetting that the equation is nonlinear.** $C[f]$ is quadratic in $f$, so a sum of two solutions is in general not a solution.
- **Treating molecular chaos as a theorem of mechanics.** It is applied only to pairs *before* they collide. After a collision the partners are correlated. This choice singles out a direction of time.
- **Using it for dense gases.** The derivation needs $nd^3\ll1$ (here $5\times10^{-4}$), so that collisions involve two molecules and are short compared with $\tau$. Molecules with internal motion need an extended collision term, and quantum gases need extra statistical factors.

## Connections

The equation has the [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md) as its equilibrium. The *H-theorem* proves that a uniform gas approaches it. The page *Relaxation time* replaces $C[f]$ by a simple decay towards a local Maxwellian, the model of Bhatnagar, Gross and Krook (1954), and the *BBGKY hierarchy* shows how the equation emerges from the Liouville equation. Solutions close to equilibrium give the *transport coefficients* of gases.
