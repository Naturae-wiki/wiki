---
id: quantum-field-theory/canonical-quantization/dirac-field
title: Dirac field
summary: Quantization of the spinor field with anticommutation relations, describing fermions and antifermions.
prerequisites: [quantum-field-theory/canonical-quantization/fock-space]
tags: [quantum-field-theory, canonical-quantization, dirac-field, fermions, anticommutators]
aliases: [campo di Dirac, quantizzazione del campo di Dirac]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 8: spinors, spin sums, anticommutators, mode expansion (with another normalization), exclusion principle, momentum-space propagator."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [free scalar field](free-scalar-field.md) describes particles without spin that can pile up in one mode without limit. Electrons do neither: they have spin one-half, and no two of them share a state. The **Dirac field** is the quantum field whose quanta behave in this way. It is built like the scalar field, by expanding in plane waves and turning the coefficients into operators, with two differences. The field has four components instead of one, and the operators obey *anti*commutation relations. The picture to keep in mind is a set of switches. Every momentum has four of them, two spin states of the particle and two of its antiparticle, and each is either off or on. This page shows that the anticommutators are not a choice: with commutators the theory would have either no state of lowest energy or states of negative norm.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, and $\omega_{\vec p} = \sqrt{|\vec p|^2 + m^2}$.

## The classical field and its plane waves

The field $\psi(x)$ is a column of four complex functions, a [spinor](../../algebra/lie-groups-and-lie-algebras/spinors.md). Its Lagrangian density is

$$
\mathcal L = \bar\psi\,(i\gamma^\mu\partial_\mu - m)\,\psi, \qquad \bar\psi = \psi^\dagger\gamma^0 ,
$$

where the four $4\times4$ matrices $\gamma^\mu$ generate a [Clifford algebra](../../algebra/lie-groups-and-lie-algebras/clifford-algebras.md), $\gamma^\mu\gamma^\nu + \gamma^\nu\gamma^\mu = 2\eta^{\mu\nu}$. Varying $\bar\psi$ gives the *Dirac equation* $(i\gamma^\mu\partial_\mu - m)\psi = 0$. Multiplied by $\gamma^0$, it reads $i\partial_t\psi = h\psi$ with

$$
h = -i\vec\alpha\cdot\nabla + \beta m, \qquad \vec\alpha = \gamma^0\vec\gamma, \qquad \beta = \gamma^0 = \begin{pmatrix}1&0\\0&-1\end{pmatrix}, \qquad \alpha_i = \begin{pmatrix}0&\sigma_i\\\sigma_i&0\end{pmatrix} .
$$

The matrices are written in $2\times2$ blocks, and $\sigma_i$ are the Pauli matrices. The differential operator $h$ has two kinds of plane-wave eigenfunctions:

- $u^s(\vec p)\,e^{i\vec p\cdot\vec x}$ with eigenvalue $+\omega_{\vec p}$;
- $v^s(\vec p)\,e^{-i\vec p\cdot\vec x}$ with eigenvalue $-\omega_{\vec p}$.

The index $s = 1, 2$ counts two spin states. With $\xi^1 = (1, 0)$ and $\xi^2 = (0, 1)$, written as columns, the spinors are

$$
u^s = \begin{pmatrix}\sqrt{\omega_{\vec p}+m}\;\xi^s\\[2pt] \dfrac{\vec\sigma\cdot\vec p}{\sqrt{\omega_{\vec p}+m}}\,\xi^s\end{pmatrix}, \qquad
v^s = \begin{pmatrix}\dfrac{\vec\sigma\cdot\vec p}{\sqrt{\omega_{\vec p}+m}}\,\xi^s\\[2pt] \sqrt{\omega_{\vec p}+m}\;\xi^s\end{pmatrix} .
$$

Three properties are used below. They follow by multiplying the blocks and using $(\vec\sigma\cdot\vec p)^2 = |\vec p|^2 = (\omega_{\vec p}+m)(\omega_{\vec p}-m)$:

$$
u^{r\dagger}(\vec p)u^s(\vec p) = v^{r\dagger}(\vec p)v^s(\vec p) = 2\omega_{\vec p}\,\delta_{rs}, \qquad u^{r\dagger}(\vec p)v^s(-\vec p) = 0,
$$

$$
\sum_su^s\bar u^s = \gamma^\mu p_\mu + m, \qquad \sum_sv^s\bar v^s = \gamma^\mu p_\mu - m .
$$

## The quantized field

The momentum conjugate to $\psi$ is $\partial\mathcal L/\partial(\partial_t\psi) = i\psi^\dagger$. The canonical rule for this field uses the anticommutator $\{A, B\} = AB + BA$. For components $a, b$ at equal times,

$$
\{\psi_a(t, \vec x), \psi_b^\dagger(t, \vec y)\} = \delta_{ab}\,\delta^3(\vec x - \vec y), \qquad \{\psi_a, \psi_b\} = \{\psi_a^\dagger, \psi_b^\dagger\} = 0 .
$$

The solution is the mode expansion

$$
\psi(x) = \int\frac{\dd^3p}{(2\pi)^3}\frac{1}{\sqrt{2\omega_{\vec p}}}\sum_{s=1}^2\left(b_{\vec p}^s\,u^s(\vec p)\,e^{-ip\cdot x} + d_{\vec p}^{s\dagger}\,v^s(\vec p)\,e^{ip\cdot x}\right),
$$

with $p\cdot x = \omega_{\vec p}t - \vec p\cdot\vec x$ and

$$
\{b_{\vec p}^r, b_{\vec q}^{s\dagger}\} = \{d_{\vec p}^r, d_{\vec q}^{s\dagger}\} = (2\pi)^3\delta^3(\vec p - \vec q)\,\delta_{rs}, \qquad \text{all other anticommutators zero.}
$$

The vacuum satisfies $b_{\vec p}^s|0\rangle = d_{\vec p}^s|0\rangle = 0$. The operator $b^\dagger$ creates a particle and $d^\dagger$ an antiparticle, both with momentum $\vec p$ and energy $+\omega_{\vec p}$. Since $(b_{\vec p}^{s\dagger})^2 = 0$, no state can hold two identical quanta. This is the fermionic [Fock space](fock-space.md).

To check the field anticommutator, insert the expansion at equal times and change $\vec p \to -\vec p$ in the second term. The matrix under the integral is $\frac{1}{2\omega_{\vec p}}\sum_s[u^su^{s\dagger}(\vec p) + v^sv^{s\dagger}(-\vec p)]$. By the spin sums it equals $\frac{1}{2\omega_{\vec p}}\,(2\omega_{\vec p}\gamma^0)\gamma^0 = 1$: the space parts and the masses cancel. The remaining integral of $e^{i\vec p\cdot(\vec x-\vec y)}$ is the delta function.

![Left: the two branches of energies of the plane-wave solutions; the upper one, solid, multiplies the operator b and the lower one, dashed, multiplies d-dagger. Right: the 16 states that the four modes of one momentum can form, arranged by charge number and energy; the number in each circle counts states, solid lines show the action of b-dagger and dashed lines that of d-dagger](../../../figures/quantum-field-theory/canonical-quantization/dirac-field-quanta.svg)

## Why anticommutators

**Energy.** The Hamiltonian density is $i\psi^\dagger\partial_t\psi - \mathcal L = \psi^\dagger h\psi$. Insert the expansion. The eigenvalues of $h$ are $\pm\omega_{\vec p}$, the products $u^\dagger v$ vanish, and the normalization $2\omega_{\vec p}$ cancels the two square roots:

$$
H = \int\dd^3x\,\psi^\dagger h\psi = \int\frac{\dd^3p}{(2\pi)^3}\,\omega_{\vec p}\sum_s\left(b_{\vec p}^{s\dagger}b_{\vec p}^s - d_{\vec p}^sd_{\vec p}^{s\dagger}\right).
$$

No rule for exchanging operators has been used yet. The minus sign is the negative energy of the $v$ solutions, and what happens next depends on the rule.

- **With anticommutators**, $-dd^\dagger = +d^\dagger d - (2\pi)^3\delta^3(0)$. Every antiparticle adds $+\omega_{\vec p}$. The constant is dropped by normal ordering, as for the scalar field, and
$$
H = \int\frac{\dd^3p}{(2\pi)^3}\,\omega_{\vec p}\sum_s\left(b_{\vec p}^{s\dagger}b_{\vec p}^s + d_{\vec p}^{s\dagger}d_{\vec p}^s\right) \ge 0 .
$$
- **With commutators**, $[\psi, \psi^\dagger] = \delta$ would require $[d, d^\dagger] = -(2\pi)^3\delta^3$, because $d^\dagger$ and not $d$ stands in $\psi$. Then $d^\dagger$ is a lowering operator in the ordinary sense, and $dd^\dagger$ counts quanta without limit. Each of them contributes $-\omega_{\vec p}$, so the energy has no lower bound. Declaring $d|0\rangle = 0$ instead makes the energies positive but gives $d^\dagger|0\rangle$ a negative norm, which cannot be a probability.

This is one case of the **spin-statistics theorem**: relativistic fields of half-integer spin must be quantized with anticommutators.

**Charge.** The Lagrangian does not change under $\psi \to e^{-i\theta}\psi$, and [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md) gives the conserved current $j^\mu = \bar\psi\gamma^\mu\psi$. Its charge, after the same reordering, is

$$
Q = \int\dd^3x\,\psi^\dagger\psi = \int\frac{\dd^3p}{(2\pi)^3}\sum_s\left(b_{\vec p}^{s\dagger}b_{\vec p}^s - d_{\vec p}^{s\dagger}d_{\vec p}^s\right).
$$

Particles count $+1$ and antiparticles $-1$. For electrons and positrons the electric charge is $-eQ$, with $e > 0$ the elementary charge. The classical $\psi^\dagger\psi$ was positive and looked like a probability density. In the field theory it is a charge density, and it can have either sign.

## Worked example: electrons and positrons

Take electrons, $m = 0.5110\unit{MeV}$, with $|\vec p| = 1.000\unit{MeV}$ along $z$. Then $\omega = \sqrt{1.000^2 + 0.5110^2} = 1.123\unit{MeV}$, $\sqrt{\omega + m} = 1.278\unit{MeV^{1/2}}$ and $|\vec p|/\sqrt{\omega + m} = 0.782\unit{MeV^{1/2}}$. The spin-up spinor is $u^1 = (1.278,\ 0,\ 0.782,\ 0)\unit{MeV^{1/2}}$. As a check,

$$
u^\dagger u = 1.634 + 0.612 = 2.246\unit{MeV} = 2\omega, \qquad \bar uu = 1.634 - 0.612 = 1.022\unit{MeV} = 2m .
$$

**States of one momentum.** The four modes $b^1, b^2, d^1, d^2$ of this momentum are each empty or full, so they form $2^4 = 16$ states, with total energies from $0$ to $4\omega = 4.492\unit{MeV}$. At energy $2\omega = 2.246\unit{MeV}$ there are six: two electrons ($Q = 2$), two positrons ($Q = -2$), and four states with one of each ($Q = 0$). The figure shows them all.

**A pair.** The state $b_{\vec p}^{s\dagger}d_{-\vec p}^{r\dagger}|0\rangle$ contains an electron and a positron with opposite momenta. It has charge zero and total momentum zero, so conservation of charge and momentum does not forbid an interaction from creating it out of energy. The energy needed is $2\omega_{\vec p}$, which is least for particles at rest: $2m = 1.022\unit{MeV}$.

## Propagator and causality

Later calculations need the time-ordered product, defined for fermions with a sign for the exchange:

$$
T\,\psi_a(x)\bar\psi_b(y) = \theta(x^0 - y^0)\,\psi_a(x)\bar\psi_b(y) - \theta(y^0 - x^0)\,\bar\psi_b(y)\psi_a(x) .
$$

Its vacuum expectation value is the propagator of the Dirac field. By the spin sums, the first term contains $\gamma^\mu p_\mu + m$ under the integral and the second $-(\gamma^\mu p_\mu - m)$. Both come from the operator $i\gamma^\mu\partial_\mu + m$ acting on the exponentials $e^{\mp ip\cdot(x-y)}$ of the scalar *Feynman propagator* $D_F$. The time derivative also acts on the step functions, but this adds only $i\gamma^0\delta(z^0)\,[D(z) - D(-z)]$ with $z = x - y$, which is zero because the two functions are equal at equal times. So $S_F(x - y) = \langle0|T\,\psi(x)\bar\psi(y)|0\rangle = (i\gamma^\mu\partial_\mu + m)D_F(x - y)$, that is

$$
S_F(x - y) = \int\frac{\dd^4p}{(2\pi)^4}\,\frac{i\,(\gamma^\mu p_\mu + m)}{p^2 - m^2 + i\epsilon}\,e^{-ip\cdot(x-y)} .
$$

In the same way, $\{\psi(x), \bar\psi(y)\} = (i\gamma^\mu\partial_\mu + m)\,[D(x - y) - D(y - x)]$, where $D(z)$ is the scalar function of the page on [microcausality](causality-and-microcausality.md). The bracket vanishes at spacelike separation. Fields there anticommute, and observables such as $j^\mu$, which contain an even number of fields, commute.

## Checks

- **Dimensions.** $\mathcal L$ has mass dimension 4 and the derivative has 1, so $\psi$ has $\tfrac32$. In the expansion, $\dd^3p$, $1/\sqrt{2\omega}$, $b$ and $u$ contribute $3 - \tfrac12 - \tfrac32 + \tfrac12 = \tfrac32$.
- **Particle at rest.** For $\vec p = 0$, $u^s = \sqrt{2m}\,(\xi^s, 0)$ and $v^s = \sqrt{2m}\,(0, \xi^s)$: particles occupy the upper two components and antiparticles the lower two.
- **Vacuum energy.** The dropped constant is $-\omega_{\vec p}$ for each momentum and spin state, that is $-4\cdot\tfrac12\omega_{\vec p}$ per momentum. A real scalar field has $+\tfrac12\omega_{\vec p}$. Fermions and bosons contribute with opposite signs.

## Common mistakes and limits

- **Saying that antiparticles have negative energy.** The solution $v$ has a negative eigenvalue, but it multiplies an operator that *creates* a quantum of energy $+\omega_{\vec p}$. No filled sea of negative-energy electrons is needed.
- **Reading $\psi$ as the wave function of an electron.** It is an operator that removes a particle or adds an antiparticle. It lowers $Q$ by one in both cases.
- **Losing signs.** $b_1^\dagger b_2^\dagger = -b_2^\dagger b_1^\dagger$, and the order of the operators is part of the definition of a state.
- **Mixing normalizations.** Some books use $u^\dagger u = \omega/m$ or $1$. Their expansions have different factors in front.
- **Applying the free field to a proton.** The proton has spin one-half, but it is made of quarks, and the free Dirac field ignores this structure.

The field here is free: the numbers of particles and of antiparticles are separately constant. Once it is coupled to the electromagnetic field, only their difference $Q$ is conserved, and pairs can be created.

## Connections

The construction repeats that of the [free scalar field](free-scalar-field.md) in the fermionic half of [Fock space](fock-space.md). The one-particle equation is treated on the page *Dirac equation*. Coupled to the *quantized electromagnetic field*, the Dirac field gives quantum electrodynamics, whose first results are on the page on *tree-level QED processes*. In the path integral, anticommuting fields become *Grassmann variables*.
