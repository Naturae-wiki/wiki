---
id: particle-physics/beyond-the-standard-model/hierarchy-problem
title: Hierarchy problem
summary: The puzzle of why the Higgs mass is so small compared with the Planck scale, requiring large cancellations.
prerequisites: [quantum-field-theory/electroweak-theory/higgs-mechanism]
tags: [particle-physics, beyond-the-standard-model, higgs-mass, naturalness, fine-tuning]
aliases: [problema della gerarchia, problema di naturalezza]
references:
  - title: The Intrinsic and Extrinsic Hierarchy Problems
    author: J. D. Wells
    url: https://arxiv.org/abs/2506.05472
    license: CC-BY-4.0
    note: "Sections 1 to 3: origin of the argument, cutoff and heavy-particle versions of the problem, technical naturalness, classes of proposed solutions."
  - title: Renormalization, Decoupling and the Hierarchy Problem
    author: K.-S. Choi
    url: https://arxiv.org/abs/2408.06406
    license: CC-BY-4.0
    note: "Introduction: the opposite view, that a cutoff has no physical meaning and that heavy fields decouple once the measured mass is imposed."
  - title: Search for direct pair production of top squarks in pp collisions at 13 TeV and 13.6 TeV in events with two oppositely charged leptons using the ATLAS detector
    author: ATLAS Collaboration
    url: https://arxiv.org/abs/2603.16191
    license: CC-BY-4.0
    note: "Source of the top-squark limit of 1060 GeV for a massless neutralino."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The masses of the $W$, the $Z$ and the Higgs boson are all near $100\unit{GeV}$. Gravity is expected to become a strong force between elementary particles near the Planck energy, $1.2\times10^{19}\unit{GeV}$. The ratio of the two scales is $10^{17}$. A large ratio is not a contradiction in itself. The **hierarchy problem** is that this one appears unstable: quantum corrections tend to pull the Higgs mass towards the highest scale to which the Higgs field is sensitive. To keep it small, contributions that have no known relation to each other must cancel to many digits.

It is a problem of explanation. The Standard Model agrees with the measurements, and no calculation of a measured quantity fails. Physicists disagree about how serious the problem is, and this page states where the disagreement lies.

We use $\hbar=c=1$ and the notation of the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md).

## The idea in words

Every field has a zero-point energy, even in the vacuum. For a field whose particles have mass $M$, this energy depends on $M$. The masses of the $W$, the $Z$ and the top quark depend on the value of the Higgs field. The zero-point energy of these fields is therefore a function of the Higgs field, and it adds to the potential that decides where the field settles.

The contribution of short wavelengths is large. If the theory is valid down to a very short distance, the added term is enormous compared with the potential that is needed. The original parameter in the Lagrangian must then be equally enormous, with the opposite sign, so that a tiny remainder is left.

Imagine a bank account that shows a balance of one euro after a deposit and a withdrawal, each of $10^{32}$ euros, made by people who have never met. Nothing forbids it. One would still ask whether the two were coordinated.

## Precise statement

The potential of the Higgs doublet is $V=-\mu^2|\phi|^2+\lambda|\phi|^4$, and the measured masses require

$$
\mu^2=\tfrac12m_h^2=(88.5\unit{GeV})^2 .
$$

This is the only parameter of the Standard Model Lagrangian with the dimension of a mass. Let $\Lambda$ be the energy above which the Standard Model must be replaced, and let the loop integrals stop there. Then

$$
\mu^2=\mu_0^2+\frac{\Lambda^2}{16\pi^2}\left(6y_t^2-\tfrac94g^2-\tfrac34g'^2-6\lambda\right)+\dots
$$

Here $\mu_0^2$ is the parameter that represents the physics above $\Lambda$, $y_t=\sqrt2\,m_t/v$ is the coupling of the top quark to the Higgs field, and the dots grow at most logarithmically. The **fine-tuning** can be measured by the ratio of the correction to $\mu^2$.

## Derivation

**Zero-point energy.** One bosonic degree of freedom of mass $M$ contributes to the energy density

$$
\frac12\int\frac{\dd^3k}{(2\pi)^3}\sqrt{\vec k^2+M^2}=\frac12\int\frac{\dd^4k}{(2\pi)^4}\ln(k^2+M^2)+\text{const},
$$

where the second integral is over Euclidean momenta. The two sides have the same derivative with respect to $M^2$, as the integral over $k_4$ shows. Expand the logarithm for large $k$. The first term that depends on $M$ is $M^2/k^2$, and $\int\dd^4k\,k^{-2}/(2\pi)^4=\Lambda^2/(16\pi^2)$. Hence

$$
\delta V=\frac{\Lambda^2}{32\pi^2}\sum_i(\pm)\,n_i\,M_i^2(\phi) ,
$$

with $n_i$ the number of degrees of freedom, a plus sign for bosons and a minus sign for fermions.

**Masses as functions of the field.** Replace $v^2$ by $2|\phi|^2$ in the mass formulas.

| field | $\pm n_i$ | $M_i^2(\phi)$ | product |
|---|---|---|---|
| $W^\pm$ | $+6$ | $\tfrac12g^2\lvert\phi\rvert^2$ | $3g^2\lvert\phi\rvert^2$ |
| $Z$ | $+3$ | $\tfrac12(g^2+g'^2)\lvert\phi\rvert^2$ | $\tfrac32(g^2+g'^2)\lvert\phi\rvert^2$ |
| top quark | $-12$ | $y_t^2\lvert\phi\rvert^2$ | $-12y_t^2\lvert\phi\rvert^2$ |
| $h$ | $+1$ | $6\lambda\lvert\phi\rvert^2-\mu^2$ | $6\lambda\lvert\phi\rvert^2-\mu^2$ |
| Goldstone fields | $+3$ | $2\lambda\lvert\phi\rvert^2-\mu^2$ | $6\lambda\lvert\phi\rvert^2-3\mu^2$ |

The top quark has 3 colors, 2 spin states, and an antiparticle. The scalar masses are the second derivatives of $V$ along the radius and perpendicular to it. Adding the terms with $|\phi|^2$ and dividing by $32\pi^2$,

$$
\delta V=\frac{\Lambda^2}{16\pi^2}\left(\tfrac94g^2+\tfrac34g'^2+6\lambda-6y_t^2\right)|\phi|^2 ,
$$

and since $\mu^2$ enters $V$ with a minus sign, this is the formula above.

## Worked example 1: size of the cancellation

With $M_W$, $M_Z$, $m_h=125.1\unit{GeV}$, $m_t=172.5\unit{GeV}$ and $v=246.2\unit{GeV}$ one has $g^2=0.426$, $g'^2=0.123$, $\lambda=0.129$, $y_t^2=0.982$. The bracket is

$$
5.89-0.96-0.09-0.77=4.06
$$

(the last digit comes from the unrounded terms), so $\delta\mu^2=0.0257\,\Lambda^2$, dominated by the top quark.

| $\Lambda$ | $\delta\mu^2/\mu^2$ |
|---|---|
| $0.55\unit{TeV}$ | $1$ |
| $1\unit{TeV}$ | $3.3$ |
| $10\unit{TeV}$ | $330$ |
| $1.2\times10^{19}\unit{GeV}$ | $5\times10^{32}$ |

If the Standard Model holds up to the Planck energy, $\mu_0^2$ must cancel the correction with an accuracy of one part in $5\times10^{32}$. This argument suggested that new particles would appear at about $1\unit{TeV}$.

![Left: size of the correction relative to the required Higgs mass parameter on logarithmic axes; the cutoff estimate, solid, equals 1 at 0.55 TeV and reaches 5e32 at the Planck energy; the effect of a heavy neutrino, dashed, equals 1 at 7 million GeV; the relative correction to the electron mass, dotted, stays below 0.2. Right: the four parts of the coefficient, top 5.89, W and Z minus 1.05, Higgs minus 0.77, sum 4.06](../../../figures/particle-physics/beyond-the-standard-model/hierarchy-tuning.svg)

## Is the cutoff real?

An objection must be taken seriously. $\Lambda$ was introduced by hand. In dimensional regularization, which works in $4-2\varepsilon$ dimensions, terms with $\Lambda^2$ never appear. In a renormalizable theory one replaces $\mu_0^2$ by the measured value, and no trace of the cutoff remains. In the Standard Model alone the coefficient of $\Lambda^2$ is therefore not a measurable quantity. Seen in this way, there is no instability to explain.

The argument returns if a heavy particle exists. Its mass $M$ is physical, and it takes the place of $\Lambda$.

**Worked example 2.** Suppose that the small neutrino masses are due to a heavy neutral fermion $N$ of mass $M$, coupled to the lepton and Higgs doublets with strength $y$. In this *seesaw* mechanism the light neutrino has $m_\nu=y^2v^2/(2M)$. The squared mass of $N$ becomes $M^2+2y^2|\phi|^2$, with two spin states. The derivative of the zero-point energy with respect to $|\phi|^2$ is then

$$
-2y^2\int\frac{\dd^4k}{(2\pi)^4}\frac1{k^2+M^2}=-\frac{2y^2}{16\pi^2}\left[\Lambda^2-M^2\ln\frac{\Lambda^2}{M^2}+\dots\right].
$$

Discard the $\Lambda^2$ term, as dimensional regularization does. A term of order $y^2M^2/(8\pi^2)$, multiplied by a logarithm, remains. Expressed through $m_\nu$ its size is

$$
|\delta\mu^2|\approx\frac{y^2M^2}{8\pi^2}=\frac{m_\nu M^3}{4\pi^2v^2} .
$$

For $m_\nu=0.05\unit{eV}$ it equals $\mu^2$ at $M=7\times10^6\unit{GeV}$, where $y\approx10^{-4}$. For $M=10^{14}\unit{GeV}$, a value often considered, it is $3\times10^{21}$ times larger. No cutoff was used. The parameters of the more complete theory would have to be adjusted to 21 digits.

The disagreement that remains concerns interpretation. Some authors stress that once the measured mass is imposed, heavy particles have only small effects on low-energy experiments, so that nothing is unstable. Others reply that this describes the small mass without explaining it.

## Why the electron does not have this problem

The correction to the electron mass in QED is

$$
\frac{\delta m_e}{m_e}\approx\frac{3\alpha}{2\pi}\ln\frac\Lambda{m_e} ,
$$

which is only $0.18$ at the Planck energy. It is proportional to $m_e$ itself. For $m_e=0$ the theory has an additional symmetry, the separate rotation of left- and right-chiral fields, and corrections cannot break a symmetry that the theory respects. Gerard 't Hooft proposed this as a criterion: a small parameter is **technically natural** if setting it to zero increases the symmetry. Setting $\mu^2=0$ in the Standard Model does not add a symmetry that survives the coupling to heavy particles.

## Proposed answers

- **A symmetry.** *Supersymmetry* pairs bosons with fermions, so that the plus and minus terms cancel up to the mass differences of the partners.
- **Compositeness.** If the Higgs boson is made of constituents bound by a new force, $\Lambda$ is the scale of that force. Loops with shorter wavelengths see the constituents. The pion is an example of such a light composite particle without spin.
- **Extra dimensions.** Gravity may be weak because it spreads into dimensions that we do not see, and the true fundamental scale may be much lower than the Planck energy.
- **No mechanism.** The value may vary between regions of the universe, or simply be what it is.

The first three predict new particles, in their simplest forms not far above $1\unit{TeV}$. None has been found. For instance, partners of the top quark in supersymmetric models are excluded up to $1.06\unit{TeV}$ under standard assumptions about their decay. The remaining tension between $\mu$ and the new scale is called the *little* hierarchy problem.

## Checks

- **Dimensions.** The coefficient of $\Lambda^2$ contains only pure numbers, as required for $\delta\mu^2$.
- **In terms of masses.** The bracket equals $3(4m_t^2-2M_W^2-M_Z^2-m_h^2)/v^2=4.06$. It would vanish for $m_t$ near $96\unit{GeV}$ with the other masses fixed.
- **Decoupling.** For $y\to0$ the heavy particle has no effect on $\mu^2$, whatever its mass.

## Common mistakes

- **"The Standard Model predicts an infinite Higgs mass."** The mass is an input. The question is why the input has this value.
- **"The problem is that the ratio is large."** The electron is $3\times10^5$ times lighter than the top quark, and that ratio is stable.
- **"The LHC has shown that there is no problem."** It has excluded some of the simplest solutions. The question remains.
- **Treating the table as a measurement.** The $\Lambda^2$ coefficient depends on the way the integral is cut off. The numbers are estimates of what to expect from physics at the scale $\Lambda$.

## Connections

The problem concerns the parameter $\mu^2$ that starts the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md). *Supersymmetry phenomenology* computes the cancellation in one proposed solution, and *grand unification* introduces heavy particles that make the problem concrete. *Precision tests of the Standard Model* limit the new particles that solutions require.
