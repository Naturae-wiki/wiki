---
id: statistical-mechanics/critical-phenomena/bkt-transition
title: Berezinskii-Kosterlitz-Thouless transition
summary: A topological transition in two-dimensional XY systems driven by the unbinding of vortex pairs.
prerequisites: [statistical-mechanics/critical-phenomena/on-models]
tags: [statistical-mechanics, bkt-transition, vortices, xy-model, topological-phase-transition]
aliases: [transizione di Berezinskii-Kosterlitz-Thouless, transizione BKT, transizione di Kosterlitz-Thouless]
references:
  - title: "Berezinskii-Kosterlitz-Thouless transition in the XY model on the honeycomb lattice: A comprehensive Monte Carlo analysis"
    author: Felipe E. F. de Andrade, L. N. Jorge, Claudio J. DaSilva
    url: https://arxiv.org/abs/2406.12076
    license: CC-BY-4.0
    note: Checked the square-lattice transition temperature, the use of the helicity modulus and the 2016 Nobel Prize.
  - title: Coulomb gas sum rules for vortex-pair fluctuations in 2D superfluids
    author: Mingyu Fan, Gary A. Williams, Karla Galdamez, Charlie McDowell
    url: https://arxiv.org/abs/2205.06371
    license: CC-BY-4.0
    note: Checked the law and constant b of the correlation length above the transition and the position of the specific heat peak.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A two-dimensional magnet whose arrows can turn in a plane has no magnetization at any temperature above zero. The theorem of Mermin and Wagner forbids it. Yet the system has a genuine phase transition. Nothing visible orders at the transition. What changes is the behaviour of whirls in the pattern of arrows: below the transition they exist only in tightly bound pairs, and above it they move freely. Vadim Berezinskii, and independently Michael Kosterlitz and David Thouless, understood this in the early 1970s. Thouless, Kosterlitz and Duncan Haldane received the 2016 Nobel Prize in Physics for work on topological phases and transitions.

## The idea in words

Two kinds of disturbance spoil the alignment of arrows in a plane. The first are the gentle twists of the page on [O(n) models](on-models.md). They can always be smoothed away by turning arrows a little.

The second are **vortices**. Walk around a closed loop and watch the arrows. They may make one full turn before you return. A small adjustment of the arrows cannot remove this full turn, because the number of turns is an integer and cannot change gradually. A property that survives every smooth deformation is called *topological*. The disturbance is anchored to a centre, where the direction of the arrow is not defined.

A lone vortex disturbs the arrows out to the edge of the sample, and so it costs much energy. A vortex next to an **antivortex**, whose arrows turn the opposite way, costs little, because at a distance the two disturbances cancel. At low temperature we therefore find only close pairs. A free vortex, however, can sit in many places, and this gives it entropy. When the temperature is high enough, entropy wins and the pairs dissociate.

![Left: arrows around a vortex (plus) and an antivortex (minus); the farther from the pair, the closer they are to parallel. Right: stiffness of the XY model against temperature from simulations of square lattices with side 8 (dashed), 16 (dash-dotted) and 32 (solid), in units of the coupling J with k the Boltzmann constant; the dotted line is 2kT/π, and the vertical line marks the transition of the infinite lattice](../../../figures/statistical-mechanics/critical-phenomena/xy-vortices-and-stiffness.svg)

## Precise statement

The XY model on a square lattice has an angle $\theta_i$ on every site and the energy

$$
E = -J\sum_{\langle ij\rangle}\cos(\theta_i-\theta_j)
$$

with $J>0$ in joules and each pair of neighbours counted once. When neighbouring angles differ little, $1-\cos\delta\approx\tfrac12\delta^2$, and $\theta$ can be treated as a smooth field. The energy above the ground state is then

$$
\Delta E = \frac J2\int|\nabla\theta|^2\,\dd^2r
$$

The **winding number** of a closed loop is the integer $q = \frac{1}{2\pi}\oint\nabla\theta\cdot\dd\vec\ell$. A vortex has $q = +1$ and an antivortex $q = -1$.

Thermal agitation softens the system. The **stiffness** or helicity modulus $\Upsilon(T)$, also in joules, is defined by the free-energy cost of a slow imposed twist, $\Delta F = \tfrac12\Upsilon\int|\nabla\theta|^2\,\dd^2r$. At $T = 0$ it equals $J$. The transition at $T_\text{BKT}$ has the following properties.

- Below $T_\text{BKT}$, $\Upsilon>0$ and correlations decay as a power, $\langle\cos(\theta_0-\theta_r)\rangle\sim r^{-\eta(T)}$, with $\eta = k_\text{B}T/(2\pi\Upsilon)$. This is called **quasi-long-range order**.
- At $T_\text{BKT}$ the stiffness jumps to zero from the universal value $\Upsilon = 2k_\text{B}T_\text{BKT}/\pi$, and there $\eta = \tfrac14$.
- Above $T_\text{BKT}$, $\Upsilon = 0$ and correlations decay exponentially over a finite length $\xi$.

Here $k_\text{B}$ is the Boltzmann constant.

## Energy against entropy

**Energy.** Around a vortex at the origin $\theta$ equals the polar angle plus a constant, so $|\nabla\theta| = 1/r$. In a sample of radius $R$ with lattice spacing $a$,

$$
E_1 = \frac J2\int_a^R\frac{1}{r^2}\,2\pi r\,\dd r = \pi J\ln\frac Ra
$$

plus a constant from the core, where the smooth description fails. The energy grows without limit with the size of the sample.

**Entropy.** The centre can occupy about $(R/a)^2$ positions, so $S = 2k_\text{B}\ln(R/a)$.

**Free energy.** Both grow as the same logarithm:

$$
F_1 = E_1-TS = \left(\pi J-2k_\text{B}T\right)\ln\frac Ra
$$

For $k_\text{B}T<\pi J/2$ a free vortex is suppressed in a large sample. For $k_\text{B}T>\pi J/2$ free vortices appear spontaneously. This argument is due to Kosterlitz and Thouless.

**The pair.** At distances much larger than their separation $r$, the fields of a vortex and an antivortex cancel. Each of the two logarithms is therefore cut off at $r$ and not at $R$, and $E_2 = 2\pi J\ln(r/a)$ plus a constant. Opposite vortices attract each other like opposite charges in two dimensions, with a force $2\pi J/r$.

**The universal jump.** The estimate used the bare coupling $J$. At finite temperature, gentle twists and small pairs lying between two distant vortices weaken their interaction. On large scales $J$ must be replaced by $\Upsilon(T)$. The phase without free vortices is stable only if $\pi\Upsilon\ge2k_\text{B}T$. The stiffness therefore cannot go to zero continuously. When it falls to $2k_\text{B}T/\pi$, vortices proliferate and destroy it.

## Power-law correlations

Below the transition, ignore vortices and expand $\theta$ in waves. By equipartition, as on the O(n) page, a wave of wavenumber $k$ has mean square amplitude $k_\text{B}T/(\Upsilon k^2)$. The difference between two points receives a contribution mainly from waves shorter than $r$, for which $2(1-\cos\vec k\cdot\vec r)$ averages to $2$:

$$
\langle(\theta_0-\theta_r)^2\rangle\approx\int_{1/r}^{1/a}\frac{2k_\text{B}T}{\Upsilon k^2}\,\frac{2\pi k\,\dd k}{(2\pi)^2} = \frac{k_\text{B}T}{\pi\Upsilon}\ln\frac ra
$$

The difference is a Gaussian variable, for which $\langle\cos\delta\rangle = e^{-\langle\delta^2\rangle/2}$. Hence

$$
\langle\cos(\theta_0-\theta_r)\rangle\sim\left(\frac ar\right)^{k_\text{B}T/2\pi\Upsilon}
$$

This is the stated exponent. Every temperature below $T_\text{BKT}$ behaves like a critical point, with its own exponent. Inserting $\Upsilon = 2k_\text{B}T/\pi$ gives $\eta = 1/4$.

## Approaching the transition from above

The [renormalization group](renormalization-group-and-universality.md) follows the stiffness and the weight of vortices as the scale $\ell = \ln(r/a)$ grows. Let $x = \pi\Upsilon/k_\text{B}T-2$, and let $y$ be proportional to the probability of a vortex core. Close to the transition Kosterlitz's equations, quoted here without proof, take the form

$$
\frac{\dd x}{\dd\ell} = -y^2,\qquad\frac{\dd y}{\dd\ell} = -xy
$$

The second one is the balance of energy and entropy again: vortices become rarer on large scales if $x>0$. Since $x\,\dd x = y\,\dd y$, the quantity $x^2-y^2$ is constant. Slightly above the transition it is negative, $-c^2$, and proportional to $T-T_\text{BKT}$. Then $\dd x/\dd\ell = -(x^2+c^2)$. Integrating from large positive to large negative $x$ takes a scale $\ell = \pi/c$. The correlation length is the size reached at that point:

$$
\xi\sim a\,\exp\left(\frac{b}{\sqrt{t}}\right),\qquad t = \frac{T-T_\text{BKT}}{T_\text{BKT}}
$$

with $b$ a constant that depends on the system. This is faster than any power, so the usual exponent $\nu$ does not exist.

## Worked examples

**Square lattice.** The simple argument gives $k_\text{B}T = \pi J/2 = 1.57J$. Large simulations give $k_\text{B}T_\text{BKT} = 0.893J$. The difference shows how much the stiffness is reduced. In our own simulation on a lattice of side $32$, $\Upsilon = 0.86J$ at $k_\text{B}T = 0.5J$, so $\eta = 0.5/(2\pi\times0.86) = 0.093$. The curves of the figure cross the line $2k_\text{B}T/\pi$ at $k_\text{B}T/J = 0.97$, $0.94$ and $0.92$ for sides $8$, $16$ and $32$, and approach $0.893$ slowly.

**Correlation length.** Simulations of the XY model give $b\approx1.5$. Leaving out the prefactor, $\xi/a$ is about $10^2$ at $t = 0.1$ and above $10^6$ at $t = 0.01$.

**Helium film.** In a superfluid film $\theta$ is the phase of the order parameter and the flow velocity is $(\hbar/m)\nabla\theta$, with $\hbar$ the reduced Planck constant and $m = 6.65\times10^{-27}\unit{kg}$ the mass of the helium-4 atom. The kinetic energy per area $\tfrac12\rho_\text{s}v^2$, with $\rho_\text{s}$ the superfluid mass per area, gives $\Upsilon = \hbar^2\rho_\text{s}/m^2$. The jump becomes

$$
\frac{\rho_\text{s}}{T_\text{BKT}} = \frac{2m^2k_\text{B}}{\pi\hbar^2} = 3.49\times10^{-8}\unit{kg\,m^{-2}\,K^{-1}}
$$

for every film, whatever its thickness or support. A film with $T_\text{BKT} = 1.2\unit K$ loses at once $4.2\times10^{-8}\unit{kg/m^2}$ of superfluid, about one atomic layer. Experiments on helium films in the late 1970s confirmed this value.

## Checks

**Dimensions.** In two dimensions $|\nabla\theta|^2\,\dd^2r$ is a pure number, so $J$ and $\Upsilon$ are energies. In the helium formula, $\mathrm{kg^2\,(J/K)/(J^2\,s^2)} = \mathrm{kg\,m^{-2}\,K^{-1}}$.

**Low temperature.** As $T\to0$, $\eta\to0$ and the correlation no longer decays.

**Consistency with Mermin and Wagner.** For any $\eta>0$ the correlation vanishes at infinite distance, so there is no magnetization in an infinite sample. The approach is slow. The magnetization of a sample of side $\mathcal L$ spacings scales as $\mathcal L^{-\eta/2}$, which at $T_\text{BKT}$ is only $0.1$ for $\mathcal L = 10^8$.

## Common mistakes and limits

- **Looking for a peak of the heat capacity at $T_\text{BKT}$.** The free energy has only an unobservably weak singularity there. The broad maximum seen in simulations lies higher, near $1.18\,T_\text{BKT}$, where many pairs dissociate.
- **Calling the low-temperature phase ordered.** It is stiff but has no magnetization.
- **Expecting vortices only above the transition.** Bound pairs are present at every temperature above zero.
- **Reading the transition from a small sample.** Size corrections shrink only with the logarithm of the size, and the jump appears rounded, as in the figure.
- **Applying the argument in other cases.** For arrows with three components a full turn can be undone by tilting them out of the plane, so there are no stable vortices and no such transition in the Heisenberg model.

## Connections

The page completes the discussion of continuous symmetries in the [O(n) models](on-models.md). The mechanism describes thin superfluid and superconducting films and ultracold atomic gases confined to a plane. A related mechanism, the unbinding of defects of the crystal lattice, describes the melting of two-dimensional solids.
