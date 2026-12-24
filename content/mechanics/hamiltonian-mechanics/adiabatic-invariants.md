---
id: mechanics/hamiltonian-mechanics/adiabatic-invariants
title: Adiabatic invariants
summary: Quantities that stay approximately constant when parameters change slowly, such as the action variable.
prerequisites: [mechanics/hamiltonian-mechanics/action-angle-variables]
tags: [adiabatic-invariant, action-variable, perturbation]
aliases: [invarianti adiabatici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Pull slowly on the string of a swinging pendulum, so that it gets shorter while it swings. The energy is not conserved, because your hand does work. The amplitude and the frequency change as well. Yet one combination of them hardly changes at all: the energy divided by the frequency. A quantity that stays almost constant while the system itself is slowly altered is an **adiabatic invariant**. For any oscillating system with one degree of freedom, it is the action variable. The picture to keep in mind is an orbit in phase space that slowly changes shape, like a drop of liquid held between two glass plates, while the area it encloses stays the same.

## Statement

Consider one degree of freedom with Hamiltonian $H(q,p;\lambda)$, in joules, where $\lambda(t)$ is a parameter controlled from outside, such as a length or a field. For each fixed $\lambda$ the motion is periodic, with period $T$ and angular frequency $\omega=2\pi/T$, and has the [action variable](action-angle-variables.md)

$$
J=\frac1{2\pi}\oint p\,\dd q ,
$$

the area inside the orbit of the frozen system divided by $2\pi$, in $\mathrm{J\,s}$. The change is **slow** if the parameter varies little in one period, and its rate of change $\dot\lambda$ varies little too. The first condition reads

$$
\epsilon=\frac{T\,|\dot\lambda|}{|\lambda|}\ll1 .
$$

**Adiabatic invariance.** While $\lambda$ changes by a finite amount over a long time, of order $T/\epsilon$, the action $J$ stays within a distance of order $\epsilon$ of its initial value, provided that the frequency does not approach zero on the way.

The energy, in contrast, follows $E=H(J,\lambda)$ at fixed $J$, and may change by a large factor.

## Why it works: the harmonic oscillator

For an oscillator with a varying frequency, $H=p^2/2m+\tfrac12m\omega(t)^2q^2$, every step can be written out. The [generating function](generating-functions.md) $F_1=\tfrac12m\omega q^2\cot\theta$ leads to action-angle variables with

$$
q=\sqrt{\frac{2J}{m\omega}}\,\sin\theta,\qquad p=\sqrt{2m\omega J}\,\cos\theta,\qquad H=\omega J .
$$

Now $\omega$ depends on time, so $F_1$ does too, and the new Hamiltonian gains a term:

$$
K=\omega J+\frac{\partial F_1}{\partial t}=\omega J+\tfrac12m\dot\omega\,q^2\cot\theta=\omega J+\frac{\dot\omega}{2\omega}\,J\sin2\theta ,
$$

where $q^2\cot\theta=\frac{2J}{m\omega}\sin\theta\cos\theta=\frac{J}{m\omega}\sin2\theta$ was used. Hamilton's equation for the action is then exact:

$$
\dot J=-\frac{\partial K}{\partial\theta}=-\frac{\dot\omega}{\omega}\,J\cos2\theta .
$$

The rate of change is proportional to $\dot\omega$, and that alone would not be enough: over the long time in which $\omega$ doubles, a steady drift at this rate would add up to a large change. What saves $J$ is the factor $\cos2\theta$. It changes sign four times per cycle, and its average over a cycle is zero. The gains and losses cancel, leaving a small ripple of relative size about $\dot\omega/(2\omega^2)$.

## The general argument

For any one-dimensional system the same steps give $K=H(J,\lambda)+\dot\lambda\,f(\theta,J,\lambda)$, where $f=\partial F_1/\partial\lambda$ is a periodic function of the angle. Therefore

$$
\dot J=-\dot\lambda\,\frac{\partial f}{\partial\theta} .
$$

The derivative of a periodic function has zero average, since $\int_0^{2\pi}(\partial f/\partial\theta)\,\dd\theta=f(2\pi)-f(0)=0$. So to first order in the slowness there is no drift. Turning "zero average" into a bound over long times is the task of averaging theory, which is not carried out here. If $\lambda(t)$ is smooth and all its derivatives vanish at both ends of the change, the net change of $J$ from start to finish is smaller than any power of $\epsilon$; for analytic changes that level off in the distant past and future it is typically exponentially small in $1/\epsilon$.

[Liouville's theorem](liouvilles-theorem.md) gives a geometric view. A whole ring of systems started on one orbit, with all phases, encloses an area that is exactly conserved. If the change is slow, all of them see the same history on average, and the ring stays close to an orbit of the frozen system, which must then have the same area.

## Slow against sudden: numbers

The figure shows an oscillator of unit mass whose frequency is raised from $1$ to $2$, in dimensionless units, starting with $E=1$ and $J=1$. The change is centred on $t=40$ and takes a few tens of time units, so $\epsilon$ is at most $0.13$. Integrating the equation of motion numerically, the energy ends at $2.00$, while $J$ ripples between $0.990$ and $1.010$ and ends within $2\times10^{-5}$ of its initial value.

If the frequency jumps at once, $q$ and $p$ have no time to change, and the new action depends on the phase at that moment. At a turning point ($p=0$) the energy $\tfrac12m\omega^2q^2$ is multiplied by $4$ and $J$ by $2$. At the centre ($q=0$) the energy is unchanged and $J$ is halved. In the run shown, $J$ jumps to $1.33$.

![An oscillator of unit mass whose frequency rises from 1 to 2. Left: the orbit before (solid) and after (dashed) a slow change; the ellipses differ in shape but enclose the same area. Right: in the slow change the energy (dashed) doubles while the action J (solid) stays at 1 apart from a small ripple. In a sudden change at time 40 the action (dotted) jumps.](../../../figures/mechanics/hamiltonian-mechanics/adiabatic-oscillator.svg)

## Worked example: shortening a pendulum

A pendulum of mass $m$ and length $\ell$ swinging with small amplitude $\theta_0$ (radians) has $\omega=\sqrt{g/\ell}$ and oscillation energy $E=\tfrac12mg\ell\,\theta_0^2$, so

$$
J=\frac E\omega=\tfrac12m\sqrt g\,\ell^{3/2}\theta_0^2 .
$$

At constant $J$, $\theta_0\propto\ell^{-3/4}$ and $E\propto\omega\propto\ell^{-1/2}$. Take $m=0.1\unit{kg}$ and shorten the string from $1.0$ to $0.5\unit m$, starting from $\theta_0=0.10\unit{rad}$:

- the amplitude becomes $0.10\times2^{3/4}=0.168\unit{rad}$, from $5.7^\circ$ to $9.6^\circ$;
- the oscillation energy grows by $\sqrt2$, from $4.9$ to $6.9\unit{mJ}$.

**An independent check.** The tension of the string is $mg\cos\theta+m\ell\dot\theta^2$. For small swings the averages over a cycle are $\langle\cos\theta\rangle=1-\theta_0^2/4$ and $\langle\ell\dot\theta^2\rangle=g\theta_0^2/2$, so the mean tension is $mg(1+\theta_0^2/4)$. The part $mg$ only lifts the hanging bob. The extra part does work $\tfrac14mg\theta_0^2\,|\dd\ell|=\frac{E}{2\ell}|\dd\ell|$ on the oscillation. Hence $\dd E/E=-\dd\ell/2\ell$ and $E\propto\ell^{-1/2}$: Newton's laws give the same answer as the invariant.

## A second case: the magnetic mirror

A particle of charge $q_e$ and mass $m$ circles around a magnetic field of magnitude $B$ at the angular frequency $\omega_c=|q_e|B/m$. The action of this circling is $\tfrac12mv_\perp^2/\omega_c$, which is a constant times the magnetic moment

$$
\mu=\frac{mv_\perp^2}{2B} ,
$$

where $v_\perp$ is the speed perpendicular to the field. If $B$ changes little during one turn, $\mu$ is an adiabatic invariant. A particle moving into a stronger static field must raise $v_\perp^2$ in proportion to $B$. Its total speed is fixed, because a magnetic field does no work, so its motion along the field slows down and may reverse. When the field grows by a factor $5$, reflection occurs if the initial angle between velocity and field satisfies $\sin^2\alpha>1/5$, that is $\alpha>26.6^\circ$. The circling itself is described in [single-particle motion in fields](../../plasma-physics/basic-concepts/single-particle-motion-in-fields.md).

## Common mistakes and limits

- **Confusing this with an adiabatic process in thermodynamics.** There the word means *without heat exchange*; here it means *slow*. A [quasi-static process](../../thermodynamics/first-law/quasi-static-processes.md) is the closer relative.
- **Expecting the energy to be conserved.** The outside agent does work.
- **"Slow" in seconds.** Only the comparison with the period matters.
- **Small but resonant changes.** A tiny periodic change of the parameter at twice the natural frequency has a small $\epsilon$, but its rate of change is not steady over a period. It keeps in step with $\cos2\theta$, the average no longer vanishes, and in a linear oscillator without friction $J$ can grow without limit. This is [parametric resonance](../oscillations/parametric-resonance.md).
- **Crossing a separatrix.** There the period becomes infinite, no change is slow, and the invariance fails.
- **Several degrees of freedom.** The result carries over when the frequencies stay away from low-order [resonances](../integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md); near them the actions can change considerably.

**Dimensional check.** $E/\omega$ is an energy times a time, an action, as $J$ must be.

## Connections

This page builds on [action-angle variables](action-angle-variables.md). Its method, removing a term with zero average, is the first step of [canonical perturbation theory](../integrable-systems-and-perturbations/canonical-perturbation-theory.md). For a quantum oscillator $E/\omega=(n+\tfrac12)\hbar$, so a constant action means that the quantum number $n$ does not change in a slow process. In the old quantum theory this robustness, stressed by Paul Ehrenfest, was a main argument for taking the action as the quantity to quantize.
