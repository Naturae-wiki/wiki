---
id: statistical-mechanics/kinetic-theory/relaxation-time
title: Relaxation time
summary: The characteristic time over which a system returns to equilibrium after a disturbance.
prerequisites: [statistical-mechanics/kinetic-theory/boltzmann-equation]
tags: [statistical-mechanics, kinetic-theory, relaxation, bgk-model, viscosity]
aliases: [tempo di rilassamento, approssimazione del tempo di rilassamento]
references:
  - title: Bhatnagar–Gross–Krook operator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bhatnagar%E2%80%93Gross%E2%80%93Krook_operator
    license: CC-BY-SA-4.0
    note: Checked the authors, the 1954 date, the use as a collision operator in the Boltzmann equation and the link between relaxation time and viscosity.
  - title: List of viscosities
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/List_of_viscosities
    license: CC-BY-SA-4.0
    note: Source of the viscosity of argon used in the worked example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Disturb a system slightly and leave it alone: it returns to equilibrium. The relaxation time says how long this takes. In a gas it also gives a practical way to solve problems, because the complicated collision integral of the [Boltzmann equation](boltzmann-equation.md) can be replaced by a simple decay with a single time constant. This page defines the relaxation time, uses it to obtain the viscosity of a gas, and explains why some disturbances vanish in less than a nanosecond while others in the same gas last for a second.

## The idea in words

Think of a crowd of molecules whose velocities have been arranged in some unusual way, for example with more motion along $x$ than along $y$. Each collision redirects two molecules almost at random. After a few collisions per molecule the arrangement is forgotten. The relaxation time is the time scale of this forgetting, and in a gas it is close to the time between collisions.

Collisions cannot erase everything, however. They conserve the number of molecules, their total momentum and their total energy. If one region holds more energy than another, collisions inside each region do not help: the energy must travel from one to the other. Relaxation in a gas therefore has two stages. First each small region reaches its own *local* equilibrium. Then the differences between regions slowly level out by transport.

## Precise statement

Let $A$ be a measurable quantity with equilibrium value $A_\text{eq}$. If a small deviation $\delta A = A-A_\text{eq}$ obeys

$$
\frac{\dd\,\delta A}{\dd t} = -\frac{\delta A}{\tau_A}\qquad\Rightarrow\qquad \delta A(t) = \delta A(0)\,e^{-t/\tau_A}
$$

then $\tau_A$, in seconds, is the **relaxation time** of $A$. After $\tau_A$ the deviation is $37\%$ of its initial value, after $3\tau_A$ it is $5\%$. The linear law is what one expects near a stable equilibrium: the rate of return vanishes at $\delta A = 0$, and its expansion for small $\delta A$ begins with a term proportional to $\delta A$. Different quantities may have different relaxation times, and some decays are not exponential.

For a gas, the **relaxation-time approximation**, or BGK model after Bhatnagar, Gross and Krook (1954), applies the same idea to the whole distribution function $f(\vec r,\vec v,t)$:

$$
\frac{\partial f}{\partial t}+\vec v\cdot\nabla_{\vec r}f+\frac{\vec F}{m}\cdot\nabla_{\vec v}f = -\frac{f-f_\text{loc}}{\tau_\text{R}}
$$

Here $m$ is the molecular mass, $\vec F$ an external force and $\tau_\text{R}$ the relaxation time, taken to be the same for all velocities. The function $f_\text{loc}$ is the **local Maxwellian**,

$$
f_\text{loc} = n\left(\frac{m}{2\pi k_\text{B}T}\right)^{3/2}\exp\left[-\frac{m(\vec v-\vec u)^2}{2k_\text{B}T}\right]
$$

where $k_\text{B}$ is the Boltzmann constant. Its density $n$, mean velocity $\vec u$ and temperature $T$ depend on position and time, and are those of $f$ itself. This choice matters: it makes the integrals of $f-f_\text{loc}$ multiplied by $1$, $m\vec v$ and $\tfrac12mv^2$ vanish, so the model conserves molecules, momentum and energy, as true collisions do.

## Uniform gas: a single decay

Suppose nothing depends on position and no force acts. The conserved $n$, $\vec u$ and $T$ are constant, so $f_\text{loc}$ is a fixed function. The equation $\partial f/\partial t = -(f-f_\text{loc})/\tau_\text{R}$ is then solved at each velocity separately:

$$
f(\vec v,t) = f_\text{loc}(\vec v)+\left[f(\vec v,0)-f_\text{loc}(\vec v)\right]e^{-t/\tau_\text{R}}
$$

Every deviation decays at the same rate. With the full collision integral this is not exact: deviations of different shape decay at somewhat different rates.

## Viscosity from the relaxation time

Let the gas flow along $x$ with a velocity $u(z)$ that changes slowly with height, at uniform $n$ and $T$. In a steady state without force the equation reads $v_z\,\partial f/\partial z = -(f-f_\text{loc})/\tau_\text{R}$. The deviation from $f_\text{loc}$ is small, so on the left we may use $f\simeq f_\text{loc}$. Only $u$ depends on $z$. Writing $c_x = v_x-u$ for the velocity relative to the flow,

$$
f-f_\text{loc}\simeq-\tau_\text{R}\,v_z\,\frac{\partial f_\text{loc}}{\partial u}\,\frac{\dd u}{\dd z} = -\tau_\text{R}\,\frac{m\,c_xv_z}{k_\text{B}T}\,f_\text{loc}\,\frac{\dd u}{\dd z}
$$

The flux of $x$ momentum along $z$ is $\Pi = \int m\,c_xv_z\,f\,\dd^3v$. The part from $f_\text{loc}$ vanishes, because it is odd in $c_x$. The rest is

$$
\Pi = -\frac{\tau_\text{R}m^2}{k_\text{B}T}\,\frac{\dd u}{\dd z}\int c_x^2v_z^2f_\text{loc}\,\dd^3v = -\frac{\tau_\text{R}m^2}{k_\text{B}T}\,n\left(\frac{k_\text{B}T}{m}\right)^2\frac{\dd u}{\dd z}
$$

since $c_x$ and $v_z$ are independent Gaussian variables of variance $k_\text{B}T/m$. Comparing with the definition of the viscosity, $\Pi = -\eta\,\dd u/\dd z$, and using the pressure $p = nk_\text{B}T$,

$$
\eta = nk_\text{B}T\,\tau_\text{R} = p\,\tau_\text{R}
$$

The relaxation time can therefore be read off from a flow measurement: $\tau_\text{R} = \eta/p$. Repeating the steps with a temperature gradient at constant pressure gives the thermal conductivity $\kappa = \tfrac52nk_\text{B}^2T\tau_\text{R}/m$.

**Comparison with the mean free time.** For hard spheres the accurate viscosity is $\eta = 0.499\,nm\bar v\lambda$, with $\bar v = \sqrt{8k_\text{B}T/\pi m}$ the mean speed, $\lambda$ the mean free path and $\tau = \lambda/\bar v$ the mean free time. Then

$$
\tau_\text{R} = \frac{0.499\,m\bar v^2}{k_\text{B}T}\,\tau = 0.499\cdot\frac8\pi\,\tau = 1.27\,\tau
$$

It takes slightly more than one collision per molecule to forget a stress.

![Left, logarithmic scale: kinetic energy anisotropy of two crossing argon beams from a Monte Carlo solution for hard spheres (circles), close to an exponential with time constant 1.27 mean free times (line). Right: decay rate of a wavy shear flow against scaled wavenumber q in the BGK model (solid), with the diffusive law valid for long waves (dashed) and the rate of a uniform disturbance (dotted)](../../../figures/statistical-mechanics/kinetic-theory/relaxation-of-stress-and-shear.svg)

## Slow relaxation of conserved quantities

Consider a shear wave, a flow $u(z,t)$ along $x$ that varies as $\cos kz$ with wavenumber $k$. Momentum is conserved, so it can only move from layer to layer. Momentum balance, $nm\,\partial u/\partial t = -\partial\Pi/\partial z = \eta\,\partial^2u/\partial z^2$, gives

$$
u\propto e^{-t/\tau_k}\cos kz,\qquad \frac{1}{\tau_k} = \nu k^2,\qquad \nu = \frac{\eta}{nm}
$$

where $\nu$ is the kinematic viscosity. The relaxation time $\tau_k$ grows as the square of the wavelength and has no upper bound. In terms of $q = kv_\text{th}\tau_\text{R}$, with $v_\text{th} = \sqrt{k_\text{B}T/m}$, the law is $\tau_\text{R}/\tau_k = q^2$. The right panel of the figure compares it with the exact solution of the BGK equation. The two agree when the wavelength is much longer than a mean free path, that is for $q\ll1$. For $q = 0.5$ the true rate is $0.214$ instead of $0.25$. Beyond $q = \sqrt{\pi/2} = 1.25$ no such exponentially decaying wave exists, and the disturbance is smeared out mainly by the free flight of the molecules.

## Worked example: argon at room conditions

Argon at $298\unit K$ and $p = 101325\unit{Pa}$ has $\eta = 22.6\unit{\mu Pa\,s}$ and mass density $nm = 1.634\unit{kg/m^3}$.

- **Local equilibrium:** $\tau_\text{R} = 2.26\times10^{-5}/101325\unit s = 2.2\times10^{-10}\unit s$. The mean free time deduced from the same data is $1.8\times10^{-10}\unit s$.
- **A flow of wavelength** $1\unit{cm}$: $\nu = 1.38\times10^{-5}\unit{m^2/s}$ and $k = 628\unit{m^{-1}}$, so $\tau_k = 1/(\nu k^2) = 0.18\unit s$.

The ratio is almost $10^9$. This separation is why fluid mechanics works: on the scale of the flow, every small region is always practically in equilibrium. At $1\unit{Pa}$ and the same temperature $\eta$ is unchanged, and $\tau_\text{R}$ grows to $23\unit{\mu s}$.

## Checks

**Dimensions.** $\eta/p$ is $\mathrm{Pa\,s/Pa} = \mathrm s$, and $\nu k^2$ is $\mathrm{(m^2/s)(1/m^2)} = \mathrm{s^{-1}}$.

**Two colliding beams.** The Boltzmann equation page follows two argon streams with opposite velocities. The left panel of the figure shows the excess of motion along $x$ in a new simulation of that case. It is $47\%$ after $\tau$, while $e^{-1/1.27} = 46\%$, and $2.5\%$ after $5\tau$, compared with $2.0\%$. The time obtained from viscosity predicts a quite different experiment well, although the beams start far from equilibrium.

**Limit** $\tau_\text{R}\to0$. Then $f\to f_\text{loc}$ everywhere, $\eta$ and $\kappa$ vanish, and the gas is an ideal fluid without friction.

## Common mistakes and limits

- **Identifying the relaxation time with the mean free time.** They are similar in a gas of equal particles, but not equal. They can differ greatly when each collision has little effect, as for a heavy particle struck by light ones.
- **Speaking of "the" relaxation time of a system.** Local stresses, large-scale flows and temperature differences in the same gas have very different ones.
- **Replacing $f_\text{loc}$ by a fixed, global Maxwellian.** This breaks the conservation laws. It is appropriate only if momentum and energy really are lost to something else, such as electrons colliding with impurities and lattice vibrations in a metal.
- **Expecting exact numbers for every coefficient.** With $c_p = 5k_\text{B}/2m$ the heat capacity per unit mass, the BGK model gives $\eta c_p/\kappa = 1$, whereas the full Boltzmann equation gives very nearly $2/3$ for a monatomic gas. A single $\tau_\text{R}$ cannot fit viscosity and conductivity together.
- **Assuming that decay is always exponential.** Systems with many widely spread time scales, such as glasses, relax more slowly than any single exponential.

## Connections

The model simplifies the [Boltzmann equation](boltzmann-equation.md), and the *H-theorem* explains the direction of the relaxation. The same exponential appears for the velocity of a Brownian particle in the *Langevin equation*, with time constant $m/\gamma$, where $\gamma$ is the friction coefficient. The coefficients $\eta$ and $\kappa$ are estimated in a different way on the page *Transport coefficients*. The page *Linear response* relates relaxation after a disturbance to the response to a varying force.
