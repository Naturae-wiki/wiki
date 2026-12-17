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

When a parameter of a periodic system, such as a spring constant or a pendulum length, is changed slowly compared with the period of the motion, the energy is no longer conserved but the action variable $J$ is, to a very good approximation. Quantities with this property are called adiabatic invariants.

## Statement

Consider a system with one degree of freedom and Hamiltonian $H(q,p;\lambda)$, where $\lambda(t)$ is an external parameter. For fixed $\lambda$ the motion is periodic with period $T(\lambda)$ and angular frequency $\omega(\lambda)$, and the [action variable](action-angle-variables.md) is

$$
J=\frac1{2\pi}\oint p\,\dd q ,
$$

the area enclosed by the orbit divided by $2\pi$. The parameter is changed **adiabatically** if during one period it changes by an amount small compared with itself:

$$
T\,\frac{|\dot\lambda|}{\lambda}\ll1 .
$$

Then $J$ is constant up to corrections that vanish as the rate of change goes to zero; for smooth $\lambda(t)$ the residual change is smaller than any power of the small ratio. The energy, in contrast, changes: $E=H(J,\lambda)$ varies with $\lambda$ at fixed $J$.

## Why the action is invariant

Because $\lambda$ varies slowly, the orbit at any moment is almost the closed curve $H(q,p;\lambda)=E$ of the frozen system. The change of $J$ per cycle comes from terms proportional to $\dot\lambda$ that oscillate with the angle variable $\theta$ and average to zero over a period, so $J$ drifts only at higher order in the slowness. In phase space the orbit is deformed slowly while enclosing the same area $2\pi J$, consistent with the area preservation of [Liouville's theorem](liouvilles-theorem.md). This is a sketch rather than a proof; the rigorous result needs averaging theory.

## Worked example: shortening a pendulum

For a pendulum of mass $m$ and length $\ell$ at small amplitude $\theta_0$, $\omega=\sqrt{g/\ell}$ and the energy is $E=\tfrac12mg\ell\,\theta_0^2$. The action is

$$
J=\frac E\omega=\tfrac12m\sqrt g\,\ell^{3/2}\theta_0^2 .
$$

If the string is pulled through a hole so slowly that $J$ is conserved, $\theta_0\propto\ell^{-3/4}$ and $E\propto\omega\propto\ell^{-1/2}$. Shorten the pendulum from $\ell=1.0\unit m$ to $0.5\unit m$ starting from $\theta_0=0.10\unit{rad}$:

$$
\theta_0'=0.10\times2^{3/4}=0.168\unit{rad},\qquad \frac{E'}{E}=\frac{\omega'}{\omega}=\sqrt2\approx1.41 .
$$

The work done by the person pulling the string supplies the extra energy.

**Other examples.** A charged particle gyrating in a slowly varying magnetic field of magnitude $B$ keeps constant $\mu=mv_\perp^2/2B$, which is why it is reflected from regions of strong field in a magnetic mirror. In the old quantum theory, quantisation conditions applied to $J$ because it is the quantity that survives slow changes of the system.

**Dimensional check.** $E/\omega$ has dimension of energy times time, an action, as $J$ must.
