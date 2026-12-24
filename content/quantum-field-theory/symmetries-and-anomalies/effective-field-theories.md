---
id: quantum-field-theory/symmetries-and-anomalies/effective-field-theories
title: Effective field theories
summary: Low-energy descriptions that keep only the relevant degrees of freedom, with higher-order terms suppressed by a heavy scale.
prerequisites: [quantum-field-theory/renormalization/renormalization-group]
tags: [quantum-field-theory, effective-field-theory, power-counting, matching, wilson-coefficients]
aliases: [teorie di campo effettive, teorie efficaci di campo, lagrangiana efficace]
references:
  - title: "Effective Field Theory Framework: Construction Strategies and Soft Collinear Effective Theory (SCET)"
    author: Z. Mustafa
    url: https://arxiv.org/abs/2405.08752
    license: CC-BY-4.0
    note: "Sections 1 and 2: top-down and bottom-up construction, matching, relevant, marginal and irrelevant operators, four-fermion theory with Wilson coefficients."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The energy levels of hydrogen were computed long before anyone knew that the proton contains quarks. The quarks were not neglected by mistake: an atom is so much larger than a proton that their effect is tiny, and most of it is hidden in two measured numbers, the mass and the charge of the proton. An **effective field theory** turns this common experience into a method of calculation. It contains only the particles that can be produced at the energies of interest. Everything heavier is replaced by local interactions among the light particles, arranged in order of importance. The picture to keep in mind is a photograph with a finite number of pixels. Details smaller than a pixel cannot be seen, but they change the colour of the pixel a little.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## Statement

Let $\Lambda$ be the mass of the lightest particle that has been left out, or more generally the energy at which new physics appears. For processes at energies $E \ll \Lambda$ the light fields are described by

$$
\mathcal L_\text{eff} = \mathcal L_{D\le4} + \sum_i\frac{c_i}{\Lambda^{D_i-4}}\,\mathcal O_i .
$$

The operators $\mathcal O_i$ are products of light fields and their derivatives at one point, and $D_i > 4$ is the mass dimension of $\mathcal O_i$, counted as on the page on [renormalizability](../renormalization/renormalizability.md). All operators allowed by the symmetries must be included. The numbers $c_i$ are dimensionless and are called **Wilson coefficients**. In a theory without small couplings they are expected to be of order 1. The first part, $\mathcal L_{D\le4}$, is an ordinary renormalizable Lagrangian.

**Power counting.** At tree level an operator of dimension $D$ contributes to a dimensionless amplitude in the proportion

$$
c\left(\frac E\Lambda\right)^{D-4} ,
$$

because $E$ is the only scale that can compensate the powers of $\Lambda$ when the light masses are negligible. In the language of the [renormalization group](../renormalization/renormalization-group.md) these operators are irrelevant: their effects die away at low energy. A calculation of a given accuracy needs a finite number of them. The sum over $i$ is infinite, but the number of constants to be measured is finite at every order in $E/\Lambda$.

There are two ways to use the method. If the complete theory is known, the $c_i$ are computed from it, a step called **matching**. If it is not known, the $c_i$ are measured, and their size gives information about $\Lambda$.

## Derivation: removing a heavy particle

Take a light scalar $\phi$ of mass $m$ and a heavy scalar $H$ of mass $M \gg m$, with

$$
\mathcal L = \tfrac12\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 + \tfrac12\partial_\mu H\,\partial^\mu H - \tfrac12M^2H^2 - \tfrac\kappa2H\phi^2 .
$$

The coupling $\kappa$ has the dimension of a mass. (To keep the energy bounded from below there must also be a term $-\lambda\phi^4$. It has no effect on the steps below and is left out.)

**Step 1: solve for the heavy field.** At tree level $H$ takes the value given by its field equation, $(\Box + M^2)H = -\frac\kappa2\phi^2$ with $\Box = \partial_\mu\partial^\mu$. Its solution is $H = -\frac\kappa2(\Box + M^2)^{-1}\phi^2$. The Lagrangian is quadratic in $H$, so inserting the solution halves the coupling term:

$$
\mathcal L_\text{int} = \frac{\kappa^2}{8}\,\phi^2\,\frac{1}{\Box + M^2}\,\phi^2 .
$$

This is still exact at tree level, but it is not local: the two factors $\phi^2$ sit at different points, about $1/M$ apart.

**Step 2: expand.** On fields that vary slowly over the distance $1/M$, $\Box$ is small compared with $M^2$, and

$$
\mathcal L_\text{int} = \frac{\kappa^2}{8M^2}\,\phi^4 - \frac{\kappa^2}{8M^4}\,\phi^2\,\Box\,\phi^2 + \frac{\kappa^2}{8M^6}\,\phi^2\,\Box^2\,\phi^2 - \cdots
$$

Every term is local. The operators have dimensions 4, 6 and 8.

**Step 3: compare amplitudes.** In the full theory $\phi\phi \to \phi\phi$ proceeds by exchange of $H$ in three channels. With the vertex $-i\kappa$ and the propagator $i/(p^2 - M^2)$,

$$
\mathcal M = \kappa^2\left(\frac{1}{M^2 - s} + \frac{1}{M^2 - t} + \frac{1}{M^2 - u}\right) ,
$$

where $s$, $t$, $u$ are the squares of the total momentum and of the two momentum transfers. In the effective theory, $\Box$ acting on $\phi^2$ gives $-s$, $-t$ or $-u$. Each channel can be formed in 8 ways, which cancels the $1/8$. The result is

$$
\mathcal M = \frac{\kappa^2}{M^2}\left[3 + \frac{s + t + u}{M^2} + \frac{s^2 + t^2 + u^2}{M^4} + \cdots\right] ,
$$

the Taylor series of the full amplitude.

![Left: exchange of a heavy particle of mass M between light ones, and below it the contact vertices that replace it, weighted by growing powers of s over M squared. Right: amplitude of one channel against energy; the sums of one, two and three terms, dotted, dashed and dash-dotted, follow the exact result, solid, at low energy and miss its growth near the mass of the heavy particle](../../../figures/quantum-field-theory/symmetries-and-anomalies/heavy-exchange-to-contact.svg)

**Redundant operators.** For external particles on their mass shell, $s + t + u = 4m^2$. The second term is then a constant, so the operator of dimension 6 does nothing that a small change of the $\phi^4$ coupling could not do. This is a general rule: an operator that can be removed with the lowest-order field equations or by a redefinition of the fields brings no independent constant. In this model the first new dependence on energy comes with dimension 8.

## Loops and logarithms

**Loops.** A loop integral runs over all momenta, also those above $\Lambda$, where the expansion is not valid. The error made there is local, so it can be absorbed into the constants $c_i$. Divergences generated by operators of dimension 6 are absorbed by operators of dimension 6, by lower ones multiplied by powers of the light masses, or by higher ones if several are inserted, and all of these are already in the list. In this sense an effective theory can be renormalized order by order. Dimensional regularization is convenient here because it introduces no power of a cutoff: loops bring powers of the light masses and momenta, and the counting stays visible.

**Logarithms.** A calculation in the full theory with two very different masses contains powers of $\frac{\lambda}{16\pi^2}\ln\frac{M^2}{m^2}$, where $\lambda$ is a dimensionless coupling. For $M = 1000\unit{GeV}$ and $m = 1\unit{GeV}$ the logarithm is $13.8$. The effective theory separates the two scales. Matching is done at $\mu = M$, where no large logarithm appears. The coefficients are then carried down with their own renormalization group equation. If

$$
\mu\frac{\dd C}{\dd\mu} = \frac{\gamma_0\lambda}{16\pi^2}\,C, \qquad \mu\frac{\dd\lambda}{\dd\mu} = \frac{b\lambda^2}{16\pi^2} ,
$$

with constants $\gamma_0$ and $b$, dividing the two equations gives $\dd\ln C/\dd\ln\lambda = \gamma_0/b$, and therefore

$$
C(\mu) = C(M)\left[\frac{\lambda(\mu)}{\lambda(M)}\right]^{\gamma_0/b} .
$$

This sums the leading logarithms to all orders. Matching, running and calculating at low energy are the three steps of most applications.

## Worked example 1: how many terms are needed

Take $M = 1000\unit{GeV}$, $\kappa = 500\unit{GeV}$, $m = 100\unit{GeV}$, a centre-of-mass energy $\sqrt s = 400\unit{GeV}$ and scattering at $90°$. Then $s = 1.6\times10^5\unit{GeV^2}$ and $t = u = -0.6\times10^5\unit{GeV^2}$. The exact tree amplitude is $0.7693$.

| highest dimension kept | term added | sum | relative error |
|---|---|---|---|
| 4 | $0.7500$ | $0.7500$ | $-2.5\%$ |
| 6 | $0.0100$ | $0.7600$ | $-1.2\%$ |
| 8 | $0.0082$ | $0.7682$ | $-0.15\%$ |
| 10 | $0.0009$ | $0.7691$ | $-0.03\%$ |

The expansion parameter is $s/M^2 = 0.16$. At $\sqrt s = M$ the full amplitude has a pole, and no finite number of terms reproduces it: there the particle $H$ can be produced and must be put back into the theory.

## Worked example 2: a scale from a small number

Only one kind of operator of dimension 5 can be built from the fields of the Standard Model. It contains two lepton doublets $\ell$ and two Higgs doublets. When the Higgs field takes its vacuum value $v/\sqrt2$, with $v = 246\unit{GeV}$, the operator becomes a neutrino mass

$$
m_\nu = \frac{c\,v^2}{\Lambda} .
$$

Neutrino oscillations require at least one mass of about $0.05\unit{eV}$ or more. If this operator is the origin and $c = 1$, then $\Lambda = (246\unit{GeV})^2/(5\times10^{-11}\unit{GeV}) = 1.2\times10^{15}\unit{GeV}$. A low-energy measurement points to a scale far beyond any accelerator. The conclusion depends on $c$: for $c = 10^{-6}$ the scale would be $10^9\unit{GeV}$.

## Other examples

- **Fermi theory** replaces the exchange of a $W$ boson of mass $80.4\unit{GeV}$ by a contact term of dimension 6. In muon decay the neglected terms are of relative order $m_\mu^2/M_W^2 \approx 2\times10^{-6}$.
- **Scattering of light by atoms.** A neutral atom of size $a$ couples to light of long wavelength through the squares of the electric and magnetic fields, with a coefficient proportional to $a^3$. Each field brings one power of the frequency $\omega$. The amplitude is proportional to $a^3\omega^2$ and the cross section, an area, to $a^6\omega^4$. Light of $450\unit{nm}$ is scattered $(700/450)^4 = 5.9$ times as much as light of $700\unit{nm}$, which is the main reason why the sky is blue. No atomic calculation was needed, only gauge invariance and dimensions.

## Checks

- **Dimensions.** $[\kappa^2/M^2] = 0$ and $[\phi^4] = 4$. In the next term, $[\kappa^2/M^4] = -2$ and $[\phi^2\Box\phi^2] = 6$.
- **Decoupling.** For $M \to \infty$ at fixed $\kappa$ all the new terms of the tree-level Lagrangian vanish. If $\kappa$ grows in proportion to $M$, a $\phi^4$ coupling survives. It is a parameter of the low-energy theory and gives no sign of its origin.

## Common mistakes and limits

- **"Non-renormalizable theories make no predictions."** They make predictions with an error estimate, $(E/\Lambda)^{n}$ for the first omitted power $n$.
- **Using the theory at $E \approx \Lambda$.** All terms are then of the same size. Growth of an amplitude towards the limit set by probability conservation is a warning.
- **Counting only operators of dimension above 4.** The terms of low dimension are the most sensitive to heavy particles. A coupling $\lambda'\phi^2H^2$ changes $m^2$ by an amount of order $\lambda'M^2/16\pi^2$. Keeping a scalar light therefore needs a cancellation or a symmetry.
- **Leaving out light particles.** The expansion is local only if every particle lighter than $\Lambda$ that takes part is a field of the theory.
- **Reading $\Lambda$ from data alone.** Experiments measure $c_i/\Lambda^{D_i-4}$. The two factors separate only with an assumption about $c_i$.

## Connections

The page builds on the flow of couplings of the [renormalization group](../renormalization/renormalization-group.md) and on the dimensional classification of [renormalizability](../renormalization/renormalizability.md). *Chiral Lagrangians* are the case in which the complete theory, quantum chromodynamics, is known but cannot be expanded at low energy, so that symmetry alone fixes the form of the operators. *Fermi theory* is treated among the weak interactions.
