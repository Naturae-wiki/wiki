---
id: quantum-field-theory/canonical-quantization/causality-and-microcausality
title: Causality and microcausality
summary: Requirement that field operators at spacelike separation commute or anticommute, so that measurements there cannot influence each other.
prerequisites: [quantum-field-theory/canonical-quantization/free-scalar-field]
tags: [quantum-field-theory, canonical-quantization, causality, microcausality, light-cone, commutator]
aliases: [causalità e microcausalità, microcausalità, commutatività locale]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Spin–statistics theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spin%E2%80%93statistics_theorem
    license: CC-BY-SA-4.0
    note: "Microcausality: fields at spacelike separation commute (bosons) or anticommute (fermions); first proof by Fierz (1939), rederived by Pauli (1940)."
  - title: Wightman axioms
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wightman_axioms
    license: CC-BY-SA-4.0
    note: "Axiom: fields with spacelike separated supports commute or anticommute; integer spin commutes, half-integer spin anticommutes."
  - title: No-communication theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/No-communication_theorem
    license: CC-BY-SA-4.0
    note: "Commuting operations cannot transmit information through an entangled state; in quantum field theory the assumption is spacelike separation."
  - title: Propagator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Propagator
    license: CC-BY-SA-4.0
    note: "The commutator of two scalar field operators (Pauli–Jordan function) vanishes at spacelike separation; the propagator involves the Bessel function K1 there."
---

In relativity no influence travels faster than light: what is done at one event can only affect events inside or on its future light cone. Two events that lie outside each other's light cones are **spacelike separated**, and neither can be the cause of anything at the other. In quantum mechanics the way one measurement disturbs another is encoded in the commutator of the two observables, so a quantum field theory respects causality if observables attached to spacelike separated regions commute. This condition is called **microcausality**, or local commutativity. For the [free scalar field](free-scalar-field.md) it is not an extra assumption but a result that can be computed, and the computation shows something worth remembering: the vacuum is correlated across spacelike distances, yet these correlations carry no signal.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, as on the prerequisite page. Events are $x = (x^0, \vec x)$ and $y = (y^0, \vec y)$, their separation is $z = x - y$, and $z^2 = (z^0)^2 - |\vec z|^2$ is negative for spacelike separation, positive for timelike separation, and zero on the light cone.

## Statement

For the real scalar field $\phi(x)$ in the Heisenberg picture,

$$
[\phi(x), \phi(y)] = 0 \qquad\text{whenever}\qquad (x - y)^2 < 0 .
$$

More generally, a field theory obeys microcausality if any two observables $A$ and $B$ built from the fields in two spacelike separated regions satisfy $[A, B] = 0$. Fields of integer spin commute at spacelike separation. Fields of half-integer spin, such as the electron field, **anticommute** instead; they are not observable themselves, and the observables built from them, such as charge and energy densities, contain an even number of field operators and therefore commute.

## Why commuting observables cannot signal

Suppose an experimenter near $y$ measures an observable $B$, with projectors $P_b$ onto its eigenspaces ($\sum_b P_b = 1$), and another near $x$ measures $A$. If the state is described by the density operator $\rho$ and the result of the first measurement is not known at $x$, the state there is the mixture $\sum_b P_b\rho P_b$, and the expectation value of $A$ is

$$
\sum_b \operatorname{Tr}(P_b\,\rho\,P_b\,A) = \operatorname{Tr}\Big(\rho\sum_b P_b A P_b\Big) = \operatorname{Tr}\Big(\rho\,A\sum_b P_b^2\Big) = \operatorname{Tr}(\rho A) .
$$

The first step uses the cyclic property of the trace, the second uses $[A, P_b] = 0$, which follows from $[A, B] = 0$, and the last uses $P_b^2 = P_b$. The same holds for every function of $A$, so the whole probability distribution of its outcomes is the one it would be if $B$ had never been measured. Whether or not the measurement at $y$ is made cannot be detected at $x$. If the two operators did not commute, the choice made at $y$ would change the statistics at $x$, and a spacelike separation would then mean a signal faster than light, which in another reference frame arrives before it is sent.

## The commutator of the free field

Insert the time-dependent mode expansion of the prerequisite page, with $p\cdot x = \omega_{\vec p}x^0 - \vec p\cdot\vec x$, into the commutator. Only $[a_{\vec p}, a_{\vec q}^\dagger] = (2\pi)^3\delta^3(\vec p - \vec q)$ and its opposite contribute, and the delta function removes one integral:

$$
[\phi(x), \phi(y)] = D(x - y) - D(y - x), \qquad D(z) = \int\frac{\dd^3p}{(2\pi)^3}\frac{1}{2\omega_{\vec p}}\,e^{-ip\cdot z} .
$$

The commutator is a number, not an operator, so it equals its own vacuum expectation value. The function $D(x - y) = \langle 0|\phi(x)\phi(y)|0\rangle$ is the vacuum correlation of the field at the two events; it is also the amplitude for a particle created at $y$ to be found at $x$.

**Lorentz invariance.** The measure $\dd^3p/2\omega_{\vec p}$ is what remains of the invariant $\dd^4p\,\delta(p^2 - m^2)$ after integrating over $p^0 > 0$, and the phase $p\cdot z$ is a scalar. So $D(\Lambda z) = D(z)$ for every transformation $\Lambda$ of the [Lorentz group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md) that can be reached continuously from the identity (rotations and boosts).

**Equal times.** For $z = (0, \vec r)$ the phase is $e^{i\vec p\cdot\vec r}$, and renaming $\vec p \to -\vec p$ in the integral shows $D(0, \vec r) = D(0, -\vec r)$. The commutator vanishes, as the equal-time canonical commutation relations already said.

**Any spacelike separation.** If $z^2 < 0$ then $|z^0| < |\vec z|$, and a boost along $\vec z$ with velocity $z^0/|\vec z|$, which is less than 1, leads to a frame where the two events are simultaneous. There $z$ becomes $(0, \vec r)$ with $|\vec r| = \sqrt{-z^2}$ and $-z$ becomes $(0, -\vec r)$. By invariance and the previous step, $D(z) = D(0, \vec r) = D(0, -\vec r) = D(-z)$, so $[\phi(x), \phi(y)] = 0$.

**Timelike separation.** No boost makes the events simultaneous, and $z$ and $-z$ lie in the future and in the past cone, which rotations and boosts never exchange. The argument fails, as it should: for $z = (t, \vec 0)$ the commutator is $-i\int\frac{\dd^3p}{(2\pi)^3}\frac{\sin(\omega_{\vec p}t)}{\omega_{\vec p}}$, which does not vanish identically. A measurement at $y$ can influence one at $x$ inside its light cone.

![Left: the light cone of an event $y$. At an event $x'$ in the shaded spacelike region the fields at $x'$ and $y$ commute; at an event $x$ inside the cone the commutator can be non-zero. Right: the vacuum correlation $D(r)$ at equal times, divided by its massless value $1/(4\pi^2r^2)$, against $mr$; it is not zero at any distance, while the commutator is exactly zero.](../../../figures/quantum-field-theory/canonical-quantization/microcausality-light-cone.svg)

The figure sets side by side the two statements that are easily confused: the commutator vanishes everywhere in the shaded region, while the correlation $D$ only falls off with distance.

## The correlation outside the light cone

At equal times and distance $r = |\vec r| > 0$, the integral over the directions of $\vec p$ gives $\int\dd^3p\,e^{i\vec p\cdot\vec r}f(|\vec p|) = \frac{4\pi}{r}\int_0^\infty p\sin(pr)f(p)\,\dd p$, and the remaining integral, understood with a convergence factor $e^{-\epsilon p}$ and $\epsilon \to 0$, is a standard one:

$$
D(r) = \frac{1}{4\pi^2 r}\int_0^\infty\frac{p\,\sin(pr)}{\sqrt{p^2 + m^2}}\,\dd p = \frac{m}{4\pi^2 r}\,K_1(mr),
$$

where $K_1$ is a modified [Bessel function](../../differential-equations/special-functions/bessel-functions.md). For $mr \ll 1$, $K_1(mr) \approx 1/(mr)$ and $D \approx 1/(4\pi^2r^2)$, the result for a massless field. For $mr \gg 1$, $K_1(mr) \approx \sqrt{\pi/2mr}\,e^{-mr}$: the correlation dies out exponentially beyond the Compton wavelength $1/m$, but it is never zero.

**Worked example.** For the neutral pion of the prerequisite page, $m = 135.0\unit{MeV}$ and $1/m = 197.3\unit{MeV\,fm}/135.0\unit{MeV} = 1.46\unit{fm}$. The ratio of $D(r)$ to the massless value is $mr\,K_1(mr)$:

| $r$ | $mr$ | $mr\,K_1(mr)$ | $[\phi(0, \vec r), \phi(0, \vec 0)]$ |
|---|---|---|---|
| $1.00\unit{fm}$ | $0.684$ | $0.743$ | $0$ |
| $5.00\unit{fm}$ | $3.42$ | $0.083$ | $0$ |
| $10.0\unit{fm}$ | $6.84$ | $0.0037$ | $0$ |

At $1.00\unit{fm}$ this gives $D = 0.743/(4\pi^2\times1.00\unit{fm^2}) = 0.0188\unit{fm^{-2}}$. Two measurements $5.00\unit{fm}$ apart are spacelike separated if they are made within $5.00\unit{fm}/c = 1.67\times10^{-23}\unit{s}$ of each other; their outcomes are then correlated at the level the table shows, and neither can be used to send a message to the other.

**Checks.** The field has dimension $[M]$ in natural units, so $D$ must have $[M]^2$: indeed $m/r$ has $[M]^2$ and $K_1$ is a pure number. Differentiating the commutator with respect to $x^0$ at equal times gives $[\pi(\vec x), \phi(\vec y)] = -i\,\delta^3(\vec x - \vec y)$, which is zero for $\vec x \ne \vec y$, as it must be for a function that vanishes in a whole neighbourhood of every equal-time pair of distinct points; the delta function sits at the tip of the cone.

## Common mistakes and connections

- **Correlation is not influence.** $D(x - y) \ne 0$ at spacelike separation means that outcomes at $x$ and $y$ are correlated, because the vacuum is an entangled state of the field in different regions. Correlations of this kind are only seen when the two records are compared, which takes an ordinary signal.
- **The one-particle amplitude alone is not causal.** $D(x - y)$ taken by itself says that a particle created at $y$ has some amplitude to be found outside the light cone. Causality is rescued by the second term, $-D(y - x)$, which comes from the $a^\dagger$ part of the field. For a complex field the two terms describe a particle travelling from $y$ to $x$ and an antiparticle travelling from $x$ to $y$: a relativistic quantum theory needs both to be causal.
- **Microcausality fixes the statistics.** If the scalar field is quantized with anticommutators, the anticommutator of two fields comes out as $D(x - y) + D(y - x)$, which is $2D \ne 0$ at spacelike separation, and the commutator does not vanish there either. Asking for microcausality forces commutators for integer spin and anticommutators for half-integer spin: this is the spin–statistics theorem (Fierz 1939, Pauli 1940).
- **A field at a point is an idealization.** $\phi(x)$ has infinite fluctuations, $D(0) = \infty$. Observables are fields averaged over a small region, and the statement is about regions all of whose points are spacelike separated.
- **Non-relativistic quantum mechanics has no light cone.** A free Schrödinger wave packet spreads to all distances at once. Microcausality is a property of relativistic field theory.

The commutator computed here is the bridge to the propagators of the theory. Multiplied by a step function, $\theta(x^0 - y^0)\,[\phi(x), \phi(y)]$ vanishes outside the future light cone and is, up to a constant factor, the [retarded Green's function](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md) of the Klein–Gordon equation. The Feynman propagator, the subject of the next page, instead orders the two fields in time, $\theta(x^0 - y^0)D(x - y) + \theta(y^0 - x^0)D(y - x)$. At spacelike separation the time order depends on the reference frame, and the definition makes sense in every frame only because there the fields commute, $D(x - y) = D(y - x)$. The Feynman propagator itself does not vanish outside the light cone, for the same reason $D$ does not.
