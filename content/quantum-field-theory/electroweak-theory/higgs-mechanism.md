---
id: quantum-field-theory/electroweak-theory/higgs-mechanism
title: Higgs mechanism
summary: Breaking of a gauge symmetry in which gauge bosons acquire mass by absorbing Goldstone modes.
prerequisites: [quantum-field-theory/electroweak-theory/goldstone-theorem, quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory]
tags: [quantum-field-theory, electroweak-theory, higgs-mechanism, gauge-bosons, spontaneous-symmetry-breaking]
aliases: [meccanismo di Higgs, meccanismo di Brout-Englert-Higgs]
references:
  - title: Spontaneous Symmetry Breaking and the Higgs Mechanism
    author: G. Burdman
    url: https://arxiv.org/abs/2512.04741
    license: CC-BY-4.0
    note: "Sections 4 and 5: abelian model, unitary gauge, W and Z masses, counting of degrees of freedom; introduction and reference list for the papers of 1964."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Checked the mass formulas of the Standard Model and the gauge-boson propagator in a general R-xi gauge."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two results seem to stand in the way of any theory of massive force carriers. Gauge invariance forbids a mass term for a gauge field. Spontaneous symmetry breaking produces massless particles, which are not seen among the weak interactions. The **Higgs mechanism** shows that the two difficulties remove each other. When a scalar field that carries a gauge charge has a nonzero value in the vacuum, the would-be massless Goldstone boson and the massless gauge boson combine into one massive particle of spin 1.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, with $D_\mu = \partial_\mu + iqA_\mu$ for a field of charge $q$.

## The idea in words

A massless particle of spin 1 has two polarizations, both transverse to its motion. A massive one can be brought to rest, where no direction is special, so it needs three. The third is the **longitudinal** polarization, along the motion. To give a mass to a gauge boson one must find one more degree of freedom, and the Goldstone boson supplies exactly one.

The [Goldstone theorem](goldstone-theorem.md) rested on the fact that a slow rotation of the vacuum from place to place costs little energy, because only the gradient of the angle matters. If the rotation is a gauge symmetry, the gauge field can compensate that gradient. A rotation of the field that varies in space is then partly a change of description. What remains physical is the mismatch between the gradient of the angle and the gauge field, and this mismatch costs energy even at infinite wavelength. That cost is a mass.

A superconductor shows the same physics without relativity. Its condensate of electron pairs carries electric charge, and a magnetic field penetrates only a short distance into it, as if the photon were massive inside. This is the Meissner effect described on the page on [superconductivity](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md). Philip Anderson pointed out the connection with particle physics. The relativistic mechanism was published in 1964 by Robert Brout and François Englert, by Peter Higgs, and by Gerald Guralnik, Carl Hagen and Tom Kibble.

## The abelian model

Take the complex field of the page on [spontaneous symmetry breaking](spontaneous-symmetry-breaking.md) and give it a charge $q$:

$$
\mathcal L = -\tfrac14F_{\mu\nu}F^{\mu\nu} + (D_\mu\phi)^*D^\mu\phi + \mu^2|\phi|^2 - \lambda|\phi|^4 , \qquad F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu .
$$

It is invariant under $\phi \to e^{-iq\Lambda(x)}\phi$, $A_\mu \to A_\mu + \partial_\mu\Lambda$. The potential has its minima at $|\phi| = v/\sqrt2$, with $v = \mu/\sqrt\lambda$. Write the field with a radial part $h$ and an angular part $\pi$, $\phi = \frac{1}{\sqrt2}(v + h)e^{i\pi/v}$. Then

$$
D_\mu\phi = \frac{e^{i\pi/v}}{\sqrt2}\left[\partial_\mu h + iq(v + h)\left(A_\mu + \frac{1}{qv}\partial_\mu\pi\right)\right].
$$

The angle appears only together with the gauge field. Define

$$
B_\mu = A_\mu + \frac{1}{qv}\partial_\mu\pi .
$$

Under a gauge transformation $\pi \to \pi - qv\Lambda$, so $B_\mu$ does not change. Adding a gradient does not alter $F_{\mu\nu}$, which can therefore be computed from $B_\mu$. The squared modulus of the bracket has no cross term, because its two parts are real and imaginary. The Lagrangian becomes

$$
\mathcal L = -\tfrac14F_{\mu\nu}F^{\mu\nu} + \tfrac12q^2(v + h)^2B_\mu B^\mu + \tfrac12\partial_\mu h\,\partial^\mu h - \lambda v^2h^2 - \lambda vh^3 - \tfrac\lambda4h^4 + \text{const} .
$$

The field $\pi$ has disappeared. This form is also what one obtains by choosing the gauge in which $\phi$ is real, called the **unitary gauge**.

**The mass.** Keep the terms quadratic in $B$. The field equation is $\partial_\mu F^{\mu\nu} + q^2v^2B^\nu = 0$. Apply $\partial_\nu$: the first term vanishes because $F^{\mu\nu}$ is antisymmetric, so $\partial_\nu B^\nu = 0$. This removes one of four components. With it the equation reduces to

$$
(\partial_\mu\partial^\mu + M^2)B^\nu = 0, \qquad M = |q|v .
$$

Three independent polarizations remain, each with energy $\sqrt{\vec p^2 + M^2}$. The scalar $h$ has mass $m_h = \sqrt{2\lambda}\,v$. It is the **Higgs boson** of the model.

**Counting.** With $v = 0$ there are $2$ polarizations of $A$ and $2$ real scalars. With $v \ne 0$ there are $3$ polarizations of $B$ and $1$ scalar. The total is $4$ in both cases.

![Left: counting of degrees of freedom in the abelian model; two transverse polarizations and two scalars become three polarizations and one Higgs scalar, with the Goldstone field turned into the longitudinal polarization. Right: amplitude for longitudinal W bosons going to Z bosons against energy; without a Higgs boson, dashed, it grows with the square of the energy and crosses 25 near 1.2 TeV, while with a Higgs boson of 125 GeV, solid, it levels off near 0.26](../../../figures/quantum-field-theory/electroweak-theory/higgs-counting-and-unitarity.svg)

## Any gauge group

Let several scalars, collected in a column $\phi$, have the vacuum value $\phi_0$, and let $D_\mu = \partial_\mu + igA^a_\mu T^a$ as on the page on [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md). For $\phi = \phi_0$ the kinetic term is $g^2A^a_\mu A^{b\mu}\,(T^a\phi_0)^\dagger(T^b\phi_0)$. Compared with $\frac12M^2_{ab}A^a_\mu A^{b\mu}$ it gives

$$
M^2_{ab} = g^2\,\phi_0^\dagger\,(T^aT^b + T^bT^a)\,\phi_0 .
$$

A combination of generators with $T\phi_0 = 0$ leaves the vacuum unchanged, and its gauge boson stays massless. Every broken generator gives a massive gauge boson. These are the generators that would have produced Goldstone bosons, so their number is $\dim G - \dim H$, where $H$ is the unbroken group.

## The electroweak theory

The gauge group is $SU(2)\times U(1)$, with fields $W^i_\mu$ and $B_\mu$ (a new use of the letter) and two couplings $g$ and $g'$. The scalar is a doublet $\phi$ with **hypercharge** $Y = \frac12$, the charge under $U(1)$:

$$
D_\mu\phi = \left(\partial_\mu + ig\tfrac{\sigma_i}{2}W^i_\mu + \tfrac i2g'B_\mu\right)\phi, \qquad \phi_0 = \frac{1}{\sqrt2}\begin{pmatrix}0\\v\end{pmatrix} .
$$

Acting on $\phi_0$ with the Pauli matrices $\sigma_i$,

$$
D_\mu\phi_0 = \frac{iv}{2\sqrt2}\begin{pmatrix}g(W^1_\mu - iW^2_\mu)\\-gW^3_\mu + g'B_\mu\end{pmatrix} ,
$$

and the squared modulus is

$$
\frac{v^2}{8}\left[g^2(W^1_\mu W^{1\mu} + W^2_\mu W^{2\mu}) + (gW^3_\mu - g'B_\mu)(gW^{3\mu} - g'B^\mu)\right] .
$$

The normalized neutral field in the last bracket is $Z = (gW^3 - g'B)/\sqrt{g^2 + g'^2}$. Reading off the masses,

$$
M_W = \tfrac12gv, \qquad M_Z = \tfrac12\sqrt{g^2 + g'^2}\,v, \qquad M_A = 0 .
$$

The combination $A = (g'W^3 + gB)/\sqrt{g^2 + g'^2}$, orthogonal to $Z$, does not appear and is massless. It belongs to the generator $Q = \frac12\sigma_3 + Y$, which gives zero on $\phi_0$. This is electric charge, and $A$ is the photon. With $\tan\theta_W = g'/g$ the masses satisfy

$$
\frac{M_W^2}{M_Z^2\cos^2\theta_W} = 1 ,
$$

a relation that does not contain $v$. It holds at lowest order when the vacuum value belongs to doublets. Of the four real scalars three become longitudinal polarizations of $W^+$, $W^-$ and $Z$, and one is the Higgs boson.

## Worked example

**The vacuum value.** At low energy the exchange of a $W$ acts as a contact interaction, whose strength is the Fermi constant, $G_F/\sqrt2 = g^2/(8M_W^2)$. Inserting $M_W = \frac12gv$, the coupling cancels: $G_F/\sqrt2 = 1/(2v^2)$. From $G_F = 1.16638\times10^{-5}\unit{GeV^{-2}}$, measured in muon decay,

$$
v = (\sqrt2\,G_F)^{-1/2} = 246.2\unit{GeV} .
$$

**The couplings.** With $M_W = 80.36\unit{GeV}$ and $M_Z = 91.19\unit{GeV}$,

$$
g = \frac{2M_W}{v} = 0.653, \qquad \sqrt{g^2 + g'^2} = \frac{2M_Z}{v} = 0.741, \qquad g' = 0.350 .
$$

The mixing angle measured in $Z$ decays gives a value of $g'$ about $2\%$ larger. The difference comes from loop corrections, which these lowest-order formulas omit.

**The Higgs boson.** With $m_h = 125.1\unit{GeV}$, $\lambda = m_h^2/(2v^2) = 0.129$. Replacing $v$ by $v + h$ in the mass terms shows that $h$ couples to $W^+W^-$ with strength $2M_W^2/v = 52.5\unit{GeV}$. The couplings of $h$ are tied to the masses it generates, and this is how the mechanism is tested.

## What the Higgs boson does at high energy

A longitudinal $W$ of energy $E$ has a polarization vector whose components are of order $E/M_W$. Amplitudes with such particles risk growing without limit. For $E \gg M_W$ they equal those of the Goldstone fields they came from, a result called the equivalence theorem. The amplitude for $W^+W^- \to ZZ$ can thus be found with the methods of the [Goldstone page](goldstone-theorem.md):

$$
\mathcal M = \frac{s}{v^2} - \frac{s}{v^2}\,\frac{s}{s - m_h^2} = -\frac{m_h^2}{v^2}\,\frac{s}{s - m_h^2} ,
$$

where $\sqrt s$ is the centre-of-mass energy. The first term is present without a Higgs boson. Conservation of probability limits the part of the amplitude with zero angular momentum. In the most restrictive combination of channels the bound is $s/(16\pi v^2) \le \frac12$, that is $\sqrt s \le \sqrt{8\pi}\,v = 1.23\unit{TeV}$. There the first term equals $8\pi \approx 25$, the dot in the figure. With only massive $W$ and $Z$, perturbation theory would fail at that energy. The exchange of $h$ cancels the growth, and the amplitude tends to $-m_h^2/v^2 = -0.26$.

## Checks

- **Dimensions.** $q$ and $g$ are numbers and $v$ is a mass, so $M = |q|v$ is a mass. $\mathcal M$ is a number.
- **No coupling.** For $q \to 0$ at fixed $v$, $M \to 0$, and the longitudinal polarization becomes the massless Goldstone boson again.
- **No hypercharge.** For $g' \to 0$, $M_Z = M_W$ and the three bosons form a degenerate triplet.

## Common mistakes and limits

- **"The gauge symmetry is broken."** Gauge transformations relate different descriptions of one state, and they remain an exact redundancy. The value $\langle\phi\rangle = \phi_0$ refers to a chosen gauge. Masses and the fields $B_\mu$ and $h$ above do not depend on that choice.
- **"The Higgs boson gives mass to the W."** The constant $v$ does. The boson $h$ is the oscillation around it.
- **"The Goldstone theorem is violated."** Its assumptions fail in a gauge theory, as its page explains.
- **Using the unitary gauge for loops.** There the propagator contains $p_\mu p_\nu/M^2$ and does not decrease at large momentum, which hides the renormalizability of the theory. Other gauges keep $\pi$ in the calculation.
- **What is not explained.** The mechanism does not say why $\mu^2 > 0$, or fix the values of $v$ and $\lambda$.

## Connections

The mechanism joins [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md) to [spontaneous symmetry breaking](spontaneous-symmetry-breaking.md). Loop corrections to the relation between $M_W$ and $M_Z$ are treated in *electroweak renormalization* and compared with data in *precision tests of the Standard Model*. The same field gives mass to quarks and leptons, as shown in *fermion masses*. The smallness of $v$ compared with other scales is the *hierarchy problem*. In some larger groups the mechanism also leads to *magnetic monopoles*.
