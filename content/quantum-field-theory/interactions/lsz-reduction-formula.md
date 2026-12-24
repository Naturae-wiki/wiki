---
id: quantum-field-theory/interactions/lsz-reduction-formula
title: LSZ reduction formula
summary: Formula relating scattering amplitudes to poles of time-ordered correlation functions of the interacting fields.
prerequisites: [quantum-field-theory/interactions/feynman-diagrams]
tags: [quantum-field-theory, interactions, lsz-formula, scattering-amplitudes, field-strength-renormalization]
aliases: [formula di riduzione LSZ, formula di Lehmann-Symanzik-Zimmermann]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Sections 6 and 9: S-matrix elements from Green functions by multiplying each leg by the inverse propagator and the free-particle factor."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Feynman diagrams](feynman-diagrams.md) compute correlation functions: vacuum expectation values of fields at chosen points of spacetime. An experiment measures something else. It sends in particles of known momenta, waits, and counts the particles that come out. The **LSZ reduction formula** connects the two. In words: a particle that travels freely for a very long time leaves a pole in the correlation function, at the value of $p^2$ equal to its squared mass, and the scattering amplitude is what multiplies the poles of all the particles involved. The picture to keep in mind is a diagram with long external legs. The legs describe the undisturbed approach and departure of the particles. Cut them off, and the collision itself remains.

The formula is named after Harry Lehmann, Kurt Symanzik and Wolfhart Zimmermann. Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. The field $\phi$ is a real scalar field with interaction, in the Heisenberg picture, and $|\Omega\rangle$ is its vacuum.

## What is needed

**The physical mass.** The mass of the particle is $m_\text{ph}$, the one that a balance or a detector would give. It differs in general from the parameter $m$ in the Lagrangian, as the tadpole example on the [Feynman diagrams](feynman-diagrams.md) page showed. Here $\omega_{\vec p} = \sqrt{|\vec p|^2 + m_\text{ph}^2}$, and external momenta satisfy $p^0 = \omega_{\vec p}$, that is $p^2 = m_\text{ph}^2$.

**One-particle states.** We normalize them as $\langle\vec p|\vec q\rangle = 2\omega_{\vec p}\,(2\pi)^3\delta^3(\vec p - \vec q)$, a form that all inertial observers agree on. For a free field this means $|\vec p\rangle = \sqrt{2\omega_{\vec p}}\,a_{\vec p}^\dagger|0\rangle$.

**The field-strength factor $Z$.** By translation and Lorentz invariance the field connects the vacuum to a one-particle state through a plane wave times a constant:

$$
\langle\Omega|\phi(x)|\vec p\rangle = \sqrt Z\,e^{-ip\cdot x} .
$$

For a free field $Z = 1$. In an interacting theory $\phi$ acting on the vacuum also produces states of several particles, and $\sqrt Z$ measures the one-particle share. The field is assumed to have $\langle\Omega|\phi|\Omega\rangle = 0$. If it does not, subtract the constant.

**The two-point pole.** Insert a complete set of states between the two fields of $\langle\Omega|T\,\phi(x)\phi(y)|\Omega\rangle$. The one-particle states give the same integral as in the free theory, multiplied by $Z$. In momentum space

$$
G(p) = \int\dd^4x\,e^{ip\cdot x}\langle\Omega|T\,\phi(x)\phi(0)|\Omega\rangle = \frac{iZ}{p^2 - m_\text{ph}^2 + i\epsilon} + (\text{terms finite at } p^2 = m_\text{ph}^2) .
$$

States of two or more particles have a continuous range of masses, which starts at $2m_\text{ph}$. They produce no pole at $m_\text{ph}^2$.

## Statement

Let $|\vec k_1\vec k_2\ \text{in}\rangle$ be the state that contained two particles with these momenta in the distant past, and $|\vec p_1\vec p_2\ \text{out}\rangle$ the one that will contain two in the distant future. Their overlap is an element of the **S-matrix**. If no outgoing momentum equals an incoming one,

$$
\langle\vec p_1\vec p_2\ \text{out}|\vec k_1\vec k_2\ \text{in}\rangle = \lim\ \prod_{j=1}^{4}\frac{q_j^2 - m_\text{ph}^2}{i\sqrt Z}\;\tilde G(p_1, p_2; k_1, k_2) ,
$$

$$
\tilde G = \int\dd^4x_1\,\dd^4x_2\,\dd^4y_1\,\dd^4y_2\;e^{i(p_1\cdot x_1 + p_2\cdot x_2 - k_1\cdot y_1 - k_2\cdot y_2)}\,\langle\Omega|T\,\phi(x_1)\phi(x_2)\phi(y_1)\phi(y_2)|\Omega\rangle ,
$$

where $q_j$ runs over the four external momenta and the limit takes each $q_j^2 \to m_\text{ph}^2$. Outgoing particles come with $e^{+ip\cdot x}$, incoming ones with $e^{-ik\cdot y}$. The same formula holds for any number of particles, with one factor for each.

**In diagrams.** Near its pole, each external leg with all its corrections is $G(q) \approx iZ/(q^2 - m_\text{ph}^2)$. Multiplying by $(q^2 - m_\text{ph}^2)/(i\sqrt Z)$ leaves $\sqrt Z$. Disconnected diagrams do not contribute when the momenta differ, as the first check below shows for the free field. So the amplitude is the sum of connected **amputated** diagrams, in which external legs and all corrections to them are removed, times $\sqrt Z$ for each external particle. One writes it as $i\mathcal M\,(2\pi)^4\delta^4(p_1 + p_2 - k_1 - k_2)$, where $\mathcal M$ is the **invariant amplitude**.

![Left: the two-point function of a solvable model, divided by i, near its pole, solid; multiplied by p² minus the exact squared mass, dashed, it passes smoothly through the value Z; multiplied by p² minus the squared Lagrangian mass, dotted, it still diverges. Right: a four-point function in which the full external propagators are cut away and the amputated part remains](../../../figures/quantum-field-theory/interactions/lsz-pole-and-amputation.svg)

## Derivation

**An operator that finds particles.** For a free field, the mode expansion can be inverted. The combination

$$
A_{\vec p}(t) = \int\dd^3x\,e^{ip\cdot x}\,(i\partial_t + \omega_{\vec p})\,\phi(x)
$$

equals $\sqrt{2\omega_{\vec p}}\,a_{\vec p}$: the part $a_{\vec p}e^{-ip\cdot x}$ of the field gets the factor $\omega + \omega$ and the part with $a_{\vec p}^\dagger$ gets $-\omega + \omega = 0$. It does not depend on time. For an interacting field we use the same definition, and now $A_{\vec p}(t)$ changes with time.

**How it changes.** Differentiate under the integral. The terms with $\omega_{\vec p}\,\partial_t\phi$ cancel, and

$$
\frac{\dd A_{\vec p}}{\dd t} = i\int\dd^3x\,e^{ip\cdot x}\,(\partial_t^2 + \omega_{\vec p}^2)\,\phi = i\int\dd^3x\,e^{ip\cdot x}\,(\partial_\mu\partial^\mu + m_\text{ph}^2)\,\phi .
$$

The last step writes $\omega_{\vec p}^2e^{ip\cdot x} = (m_\text{ph}^2 - \nabla^2)e^{ip\cdot x}$ and integrates by parts twice. Integrating over all times,

$$
A_{\vec p}(+\infty) - A_{\vec p}(-\infty) = i\int\dd^4x\,e^{ip\cdot x}\,(\partial_\mu\partial^\mu + m_\text{ph}^2)\,\phi(x) ,
$$

and the adjoint relation is $A_{\vec k}^\dagger(-\infty) - A_{\vec k}^\dagger(+\infty) = i\int\dd^4y\,e^{-ik\cdot y}\,(\partial_\mu\partial^\mu + m_\text{ph}^2)\,\phi(y)$. A free field makes both sides zero.

**What it does at large times.** Apply $A_{\vec k}^\dagger(t)$ to the vacuum. The one-particle state appears with the constant coefficient $\sqrt Z$. A state of several particles with total momentum $\vec k$ has energy $E > \omega_{\vec k}$ and appears with the phase $e^{i(E - \omega_{\vec k})t}$. When the momentum is smeared into a normalizable wave packet, one integrates over a continuous range of $E$, and these oscillations average to zero as $t \to \pm\infty$. So $A_{\vec k}^\dagger(\pm\infty)/\sqrt Z$ creates exactly one particle. By the same argument $A_{\vec p}(\pm\infty)|\Omega\rangle = 0$. Packets with different velocities are far apart in the distant past, which allows several particles to be created one after another.

**Reduction.** The overlap is therefore

$$
\langle\vec p_1\vec p_2\ \text{out}|\vec k_1\vec k_2\ \text{in}\rangle = \frac{1}{Z^2}\langle\Omega|A_{\vec p_1}(\infty)A_{\vec p_2}(\infty)A_{\vec k_1}^\dagger(-\infty)A_{\vec k_2}^\dagger(-\infty)|\Omega\rangle .
$$

The operators are already in time order, so a $T$ may be written in front. Now replace each $A_{\vec p}(\infty)$ by $A_{\vec p}(-\infty)$ plus the integral found above. Under the $T$, the operator $A_{\vec p}(-\infty)$ moves to the right, next to the creation operators of the incoming particles. It commutes with them when the momenta differ, reaches $|\Omega\rangle$ and gives zero. In the same way $A_{\vec k}^\dagger(+\infty)$ moves to the left and gives zero on $\langle\Omega|$. Only the integrals survive, one for each particle:

$$
\prod_{j}\left[\frac{i}{\sqrt Z}\int\dd^4x_j\,e^{\pm iq_j\cdot x_j}\,(\partial_{j}^2 + m_\text{ph}^2)\right]\langle\Omega|T\,\phi(x_1)\phi(x_2)\phi(y_1)\phi(y_2)|\Omega\rangle .
$$

The time derivatives stand outside the $T$, because they come from differences of the whole ordered product at two times. In the Fourier transform $\partial^2 + m_\text{ph}^2$ becomes $-(q^2 - m_\text{ph}^2)$, and $-i(q^2 - m_\text{ph}^2) = (q^2 - m_\text{ph}^2)/i$. This is the statement.

## Worked examples

**Two-particle scattering at lowest order.** In $\phi^4$ theory with coupling $\lambda$, the connected four-point function at first order is $-i\lambda\int\dd^4z$ times four propagators from $z$ to the external points. Its Fourier transform is $-i\lambda\,(2\pi)^4\delta^4(p_1 + p_2 - k_1 - k_2)\prod_j\frac{i}{q_j^2 - m^2}$. At this order $m_\text{ph} = m$ and $Z = 1$, the four factors cancel the four propagators, and

$$
\mathcal M = -\lambda .
$$

**The wrong mass spoils the result.** With the numbers of the Feynman diagrams page, $m = 135.0\unit{MeV}$ and $\Sigma = 2934\unit{MeV^2}$, the summed tadpole chain makes each leg $i/(p^2 - m^2 - \Sigma)$, and $m_\text{ph} = 145.5\unit{MeV}$. The factor $(p^2 - m_\text{ph}^2)/i$ cancels it exactly. Had we used $p^2 - m^2$ instead, each leg would have left $(p^2 - m^2)/(p^2 - m^2 - \Sigma)$, which is infinite at $p^2 = m_\text{ph}^2$ and zero at $p^2 = m^2$.

**A model with $Z < 1$.** The quartic oscillator $H = \tfrac12\pi_q^2 + \tfrac12m^2q^2 + \frac{g}{4!}q^4$ is $\phi^4$ theory reduced to one mode. Its two-point function is $G = \sum_n\frac{i\,r_n}{E^2 - (E_n - E_0)^2}$ with $r_n = 2(E_n - E_0)|\langle n|q|0\rangle|^2$. For $g = 10\,m^3$, numerical diagonalization gives $m_\text{ph} = E_1 - E_0 = 1.562\,m$ and $Z = r_1 = 0.9947$. The next pole, at $5.606\,m$, has weight $0.0053$. The figure shows this function. One oscillator has no scattering, but its poles behave as described.

## Checks

- **Free field.** $\tilde G$ is then a sum of products of two propagators. Each product has two poles, too few to compensate four vanishing factors $q_j^2 - m^2$, so the result is zero: free particles do not scatter.
- **Sum of weights.** The commutator $[q, \pi_q] = i$ forces $\sum_nr_n = 1$, and no $r_n$ is negative, hence $0 \le Z \le 1$. In the example $0.9947 + 0.0053 = 1.0000$.
- **Dimensions.** $\tilde G$ has mass dimension $4 - 16 = -12$ and the four factors bring $+8$. The total is $-4$. The overlap of four states $|\vec p\rangle$, each of dimension $-1$, has the same dimension, and so has $\delta^4$ times a dimensionless $\mathcal M$.

## Common mistakes and limits

- **Setting $q^2 = m_\text{ph}^2$ too early.** The correlation function is infinite there and the factor in front is zero. Only the product has a limit.
- **Keeping corrections on external legs.** They are already counted in $m_\text{ph}$ and $\sqrt Z$.
- **Using $Z$ instead of $\sqrt Z$** for each particle. One factor $\sqrt Z$ of the pole belongs to the collision, the other to the removed leg.
- **Taking $\phi$ to be special.** Any local operator built from the fields with $\langle\Omega|\phi|\vec p\rangle \neq 0$ gives the same S-matrix, with its own $Z$. This is why composite particles can be treated too.
- **Applying it to massless particles without care.** If photons or other massless quanta are present, states of several particles start at the same mass as one particle, and the pole is no longer isolated. Unstable particles have no asymptotic states at all.

The argument about wave packets is given here in outline. In perturbation theory $Z$ also contains divergent integrals, which *renormalization* handles.

## Connections

The formula completes the chain that began with the [interaction picture](interaction-picture-in-qft.md): Lagrangian, correlation functions, [Feynman diagrams](feynman-diagrams.md), amplitudes. The poles come from the [Feynman propagator](../canonical-quantization/feynman-propagator.md). The next page, *S-matrix and cross sections*, turns $|\mathcal M|^2$ into rates. For electrons and photons each external leg also leaves behind a spinor or a polarization vector.
