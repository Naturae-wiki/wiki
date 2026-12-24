---
id: particle-physics/electromagnetic-and-strong-interactions/confinement
title: Confinement
summary: The fact that colored particles cannot be isolated and appear only in color-neutral hadrons.
prerequisites: [particle-physics/electromagnetic-and-strong-interactions/color]
tags: [particle-physics, confinement, qcd, string-tension, hadrons]
aliases: [confinamento, confinamento del colore, confinamento dei quark]
references:
  - title: Color confinement
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Color_confinement
    license: CC-BY-SA-4.0
    note: Checked the definition, the flux tube and string breaking, the area law of the Wilson loop, the absence of an analytic proof, and that a large coupling alone is not the explanation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Knock an electron out of an atom and it flies away, free. Knock a quark out of a proton, with any energy you like, and what comes out is a spray of pions, protons and other hadrons. No detector has ever recorded a particle that carries [color](color.md). **Confinement** is the name of this fact: colored particles are not found in isolation, only inside combinations that are neutral in color. The symmetry of color says which states are neutral. It does not say that the others cannot exist alone. That is a property of the dynamics, and it is remarkable because the same quarks behave as almost free when they are close together.

## The idea in words

Pull two electric charges apart. Their field lines spread out through space, the force falls as $1/r^2$, and a finite energy is enough to separate them completely.

The gluon field behaves differently because gluons carry color themselves and act on one another. When a quark and an antiquark move apart, the field between them does not spread. It is squeezed into a narrow **flux tube**, also called a string, of nearly constant thickness. Each additional femtometre of tube costs the same additional energy. The force does not weaken with distance, and an infinite separation would cost an infinite energy.

In practice the tube does not grow for ever. When it has stored enough energy, a new quark and antiquark appear along it, and it breaks into two shorter pieces. Each piece is again neutral. It is like cutting a bar magnet to isolate its north pole: one obtains two magnets.

## Precise statement

For very heavy quarks, which can be considered at rest, the energy of a neutral quark-antiquark pair depends only on their separation $r$. A good description is

$$
V(r)=-\frac43\,\frac{\alpha_s\hbar c}r+\sigma r,\qquad\sigma\approx0.9\unit{GeV/fm}.
$$

The first term is the one-gluon exchange found on the page about color, with $\alpha_s$ the dimensionless strong coupling. The second is confinement. The constant $\sigma$, an energy per unit length and therefore a force, is the **string tension**. In natural units, with $\hbar=c=1$, it is quoted as $\sigma\approx0.18\unit{GeV^2}$; dividing by $\hbar c=0.1973\unit{GeV\,fm}$ gives $0.912\unit{GeV/fm}$, the value used below.

Three statements should be kept apart.

- **Observation**: no free particle with color has been found.
- **Linear potential**: in the theory without light quarks, $V(r)$ grows without limit in proportion to $r$. Numerical computations on a space-time lattice show this clearly.
- **Proof**: a mathematical derivation of confinement from the equations of quantum chromodynamics does not exist yet.

## Where the linear term comes from

The step from "the field is squeezed" to "the energy is linear" is a short calculation. We use the electrostatic analogy, with $D$ for the field strength in suitable units.

**Field that spreads.** The flux $\Phi$ leaving a charge is fixed by the charge. At distance $\rho$ it is distributed over a sphere, so $D=\Phi/4\pi\rho^2$. The energy density is $\tfrac12D^2$. The energy outside a radius $\rho_0$ is

$$
\int_{\rho_0}^\infty\frac12\Big(\frac\Phi{4\pi\rho^2}\Big)^24\pi\rho^2\,\dd\rho=\frac{\Phi^2}{8\pi\rho_0},
$$

which is finite. The energy needed to pull two charges completely apart is finite too.

**Field in a tube.** If instead the same flux runs through a tube of constant cross section $A$, then $D=\Phi/A$ everywhere in it and the energy is

$$
E=\frac12\Big(\frac\Phi A\Big)^2A\,r=\frac{\Phi^2}{2A}\,r=\sigma r .
$$

The narrower the tube, the larger the tension. The calculation does not explain *why* the tube has a constant section. For that one needs the full theory. A useful comparison is a type II superconductor, which allows magnetic flux to enter only in thin tubes. The vacuum may act in a similar way on the color-electric field.

**A criterion for a field theory.** Imagine creating a heavy pair, holding it at separation $r$ for a time $t$, and then letting it annihilate. In imaginary time a state of energy $V$ contributes a factor $\mathrm e^{-V(r)t/\hbar}$. If $V=\sigma r$, this becomes $\mathrm e^{-\sigma rt/\hbar}$: the exponent is proportional to the *area* $r\times t$ of the rectangle traced in space-time. This **area law** for the so-called Wilson loop, introduced by Kenneth Wilson in 1974, is the standard signature of confinement in lattice computations.

![Left: energy of a heavy quark-antiquark pair against distance, the sum of an attractive Coulomb part and a rising linear part; beyond about 1.25 fm the state of two separate mesons is lower and the string breaks. Right: spin against squared mass for four light mesons, which lie on a straight line as expected for a rotating string](../../../figures/particle-physics/electromagnetic-and-strong-interactions/linear-potential-and-regge.svg)

## Worked example: the size of the force

Take $\tfrac43\alpha_s=0.4$, that is $\alpha_s=0.3$.

- At $r=0.1\unit{fm}$ the two terms are $-0.789\unit{GeV}$ and $+0.091\unit{GeV}$: the pair feels an almost pure Coulomb attraction.
- They cancel at $r=\sqrt{0.4\,\hbar c/\sigma}=0.29\unit{fm}$.
- At $1\unit{fm}$ they are $-0.079$ and $+0.912\unit{GeV}$: the linear part has won.

In SI units the tension is

$$
\sigma=\frac{0.912\times10^9\times1.602\times10^{-19}\unit{J}}{10^{-15}\unit{m}}=1.46\times10^5\unit{N},
$$

the weight of about 15 tonnes, acting between two particles. The electric force between two unit charges at $1\unit{fm}$ is $231\unit{N}$, more than 600 times smaller. To stretch such a string to one metre would take $1.46\times10^5\unit{J}$.

**Where the string breaks.** A computation with two species of light quark, somewhat heavier than the real ones, found that beyond $r\approx1.25\unit{fm}$ the lowest state is two separate mesons, each made of one heavy and one light quark. Our formula gives $V=1.08\unit{GeV}$ there. The size is reasonable: a new light pair with the mass that quarks effectively have in hadrons, about $0.3\unit{GeV}$ each, already costs $0.6\unit{GeV}$, and $V$ itself is defined only up to a constant. Beyond this point the energy no longer depends on $r$.

## A test with light mesons

Light quarks move too fast for a potential to make sense, but the string picture still gives a prediction. Consider a straight string of tension $\sigma$ and length $2R$, with quarks of negligible mass at the ends, rotating so that the ends move at the speed of light. In natural units the element at distance $\rho$ from the centre has velocity $\rho/R$ and energy $\sigma\,\dd\rho/\sqrt{1-\rho^2/R^2}$. Integrating, with $\rho=R\sin\varphi$,

$$
M=2\int_0^R\frac{\sigma\,\dd\rho}{\sqrt{1-\rho^2/R^2}}=\pi\sigma R,\qquad
J=2\int_0^R\frac{\sigma\,\rho\,(\rho/R)\,\dd\rho}{\sqrt{1-\rho^2/R^2}}=\frac{\pi\sigma R^2}2 .
$$

Eliminating $R$ gives the total angular momentum of the string,

$$
J=\frac{M^2}{2\pi\sigma}.
$$

Spins of mesons that differ only by rotation should lie on a straight line when plotted against $M^2$, a **Regge trajectory**. The mesons $\rho(770)$, $a_2(1320)$, $\rho_3(1690)$ and $a_4(1970)$ have spins 1, 2, 3, 4 and masses $0.775$, $1.318$, $1.689$ and $1.967\unit{GeV}$. A straight-line fit has slope $0.915\unit{GeV^{-2}}$, hence

$$
\sigma=\frac1{2\pi\times0.915\unit{GeV^{-2}}}=0.174\unit{GeV^2}=0.88\unit{GeV/fm}.
$$

This agrees with the tension obtained from heavy quarks, an entirely different source. The line does not pass through the origin: the intercept of $0.43$ comes from the quark spins and from quantum effects that the classical string ignores. For $J=4$ the string would have length $2R=2M/\pi\sigma\approx1.4\unit{fm}$.

## Checks and limits

- **Dimensions.** $\sigma r$ is an energy. In natural units energy per length is (energy)$^2$, and $M^2/\sigma$ is a pure number, as $J$ must be when $\hbar=1$.
- **Short distance.** For $r\to0$ the linear term vanishes. There the coupling $\alpha_s$ itself decreases, which is called *asymptotic freedom*.
- **High temperature.** Lattice calculations show that near $T=156.5\unit{MeV}/k_\text{B}=1.8\times10^{12}\unit{K}$ hadronic matter changes smoothly into a plasma of quarks and gluons. Even there no single quark leaves the system: the plasma is neutral as a whole.
- **The top quark.** Its lifetime is $4.6\times10^{-25}\unit{s}$, about seven times shorter than the $3.3\times10^{-24}\unit{s}$ light needs to cross $1\unit{fm}$. It decays before a hadron can form around it, but its decay products are confined as usual.

## Common mistakes

- **"The force grows with distance."** The *energy* grows. The force tends to a constant.
- **"The potential rises for ever."** Only without light quarks. In nature the string breaks, and confinement then shows itself in the neutrality of all fragments, not in an infinite potential.
- **"The coupling is strong, so quarks are confined."** A large coupling at long distance is not a sufficient explanation by itself. What has to be explained is why the field gathers into a tube, and the color charge of the gluons is regarded as an essential ingredient.
- **"Confined" means "bound".** A bound electron can be freed with a finite energy. A quark cannot be freed at any energy.
- **"Quarks are therefore only a mathematical device."** They are seen as point-like scatterers in deep inelastic scattering, and as the origin of jets.

## Connections

The page starts from the neutral states and color factors of [color](color.md), and it explains why the [quark model](../symmetries/quark-model.md) contains only certain combinations. *Jets* follows the breaking of the string in high-energy collisions. *Lattice QCD* describes the numerical method, and *Yang-Mills theory* the self-interaction of gluons. In nuclear physics the *nuclear force* is what remains, outside neutral nucleons, of the much stronger force between quarks.
