---
id: particle-physics/electromagnetic-and-strong-interactions/jets
title: Jets
summary: Collimated sprays of hadrons from the fragmentation of high-energy quarks and gluons.
prerequisites: [particle-physics/electromagnetic-and-strong-interactions/parton-model, particle-physics/electromagnetic-and-strong-interactions/color]
tags: [particle-physics, jets, qcd, gluons, hadronization]
aliases: [getti, getti adronici, jet adronici]
references:
  - title: The Discovery of the Gluon
    author: John Ellis
    url: https://arxiv.org/abs/2612.04547
    license: CC-BY-4.0
    note: Checked the 1975 SPEAR evidence and angular fit, the three-jet formula, the 1976 proposal, the 1979 PETRA events and the 1980 test of the gluon spin.
  - title: Determination of the strong coupling and its running from measurements of inclusive jet production
    author: CMS Collaboration
    url: https://arxiv.org/abs/2412.16665
    license: CC-BY-4.0
    note: Source of the strong coupling from jets, 0.1176 at the Z mass, and of its value 0.0821 at 1.6 TeV.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A quark or a gluon knocked out of a proton never reaches a detector. What arrives is a **jet**: a narrow bundle of hadrons, mostly pions, flying in nearly the direction of the original parton and sharing its energy. Jets are the closest thing to a picture of quarks and gluons that experiments can take. They showed that quarks have spin one half, they revealed the gluon, and today they are used to measure the strength of the strong force at distances below a thousandth of the proton radius.

## The idea in words

Follow a quark and an antiquark created back to back with high energy. Two things happen, at very different scales.

First, while the pair is still close together, the quark may radiate gluons, as an accelerated electron radiates photons. Most of this radiation is either soft or close to the direction of the quark. The radiated gluons can radiate in turn, and a **parton shower** develops.

Later, at separations around $1\unit{fm}$, [color](color.md) cannot be spread any further. The field between the partons breaks up into quark-antiquark pairs, which combine into neutral hadrons. This step is called **hadronization**. It cannot be calculated from first principles at present, but it is gentle: it gives hadrons a momentum of only a few tenths of a GeV across the direction of the parton, whatever the parton's energy. A fast parton therefore produces a narrow spray, and its energy and direction survive almost unchanged.

## Precise statement

We use $\hbar=c=1$. In a collision of two protons one describes a particle of energy $E$ and momentum $\vec p$ by its momentum transverse to the beam, $p_T$, its azimuth $\phi$ around the beam, and its **rapidity** $y=\frac12\ln\frac{E+p_z}{E-p_z}$, with $z$ along the beam. A boost along the beam shifts all rapidities by the same amount, so the separation

$$
\Delta R_{ij}=\sqrt{(y_i-y_j)^2+(\phi_i-\phi_j)^2}
$$

does not depend on the motion of the colliding partons along the beam.

A jet is not an object found in nature with a label. It is the output of a **jet algorithm**, a rule that groups particles. The one most used at the Large Hadron Collider (LHC), called **anti-$k_t$**, was proposed by Cacciari, Salam and Soyez in 2008. It computes

$$
d_{ij}=\min\left(\frac1{p_{T,i}^2},\frac1{p_{T,j}^2}\right)\frac{\Delta R_{ij}^2}{R^2},\qquad d_{i\text{B}}=\frac1{p_{T,i}^2},
$$

for all particles and pairs. If the smallest number is a $d_{ij}$, particles $i$ and $j$ are merged by adding their four-momenta. If it is a $d_{i\text B}$, object $i$ is declared a jet and removed. The procedure repeats until nothing is left. The dimensionless radius $R$ is chosen by the user, often $0.4$. The hardest particles have the smallest $d$, so soft ones gather around them, and an isolated hard particle gives a circular jet of radius $R$.

A useful algorithm must be **infrared and collinear safe**: the jets must not change if a particle of vanishing energy is added, or if one particle is replaced by two parallel ones with the same total momentum. The next sections show why.

## Why jets are narrow

A simple model gives the size of the effect. Let a parton of energy $E$ turn into hadrons spread uniformly in rapidity $y$ along its own direction, with $N$ hadrons per unit from $0$ to $Y$. Each has transverse momentum $k_T$ relative to the axis and mass $m$. With $m_T=\sqrt{m^2+k_T^2}$, the energy of a hadron is $m_T\cosh y$ and its momentum along the axis $m_T\sinh y$. Adding them up,

$$
E=\int_0^YNm_T\cosh y\,\dd y=Nm_T\sinh Y,\qquad
\sum p_\parallel=Nm_T(\cosh Y-1),\qquad \sum k_T=Nk_TY .
$$

The half-opening angle $\delta$ of the spray follows from

$$
\tan\delta=\frac{\sum k_T}{\sum p_\parallel}=\frac{k_T}{m_T}\,\frac{Y}{\cosh Y-1}\;\approx\;\frac{Nk_T}{E}\,\ln\frac{2E}{Nm_T}\quad(E\gg Nm_T).
$$

The number of hadrons $NY$ grows as a logarithm, while the angle falls almost as $1/E$. Take $N=3$, $k_T=0.35\unit{GeV}$ and the pion mass, $m=0.14\unit{GeV}$, as reasonable round values. Then $\delta=36^\circ$ for $E=3.7\unit{GeV}$, $15^\circ$ for $13.7\unit{GeV}$ and $0.8^\circ$ for $500\unit{GeV}$.

![Left: momenta of the hadrons in a three-jet event computed with the simple model, with jets of 12.7, 11.0 and 6.3 GeV drawn solid, dashed and dotted. Right: half-opening angle from the model against jet energy, falling from 36 degrees at 3.7 GeV to 15 degrees at 13.7 GeV and 0.8 degrees at 500 GeV](../../../figures/particle-physics/electromagnetic-and-strong-interactions/three-jets-and-collimation.svg)

This matches history. In 1975 the Mark I experiment at the SPEAR collider found two-jet structure at total energies of $6.2$ and $7.4\unit{GeV}$, but only statistically, not visibly in single events. At PETRA in Hamburg, near $30\unit{GeV}$, jets could be seen by eye. At LHC energies the model is too optimistic: there the width comes mainly from radiated gluons, not from hadronization.

## Gluon radiation and the third jet

In $e^+e^-\to q\bar qg$, let $x_1$, $x_2$, $x_3$ be the energies of quark, antiquark and gluon divided by the beam energy $\sqrt s/2$, so $x_1+x_2+x_3=2$. Lowest-order quantum chromodynamics gives (we quote the result)

$$
\frac1\sigma\frac{\dd^2\sigma}{\dd x_1\,\dd x_2}=\frac{2\alpha_s}{3\pi}\,\frac{x_1^2+x_2^2}{(1-x_1)(1-x_2)},
$$

where $\sigma$ is the cross section for $q\bar q$ and $\alpha_s$ the strong coupling. To see where it is large, neglect masses. The pair of partons 2 and 3 has squared mass $s(1-x_1)$, and also $\frac s2x_2x_3(1-\cos\theta_{23})$, with $\theta_{23}$ the angle between them. Hence $1-x_1=\frac12x_2x_3(1-\cos\theta_{23})$, and likewise for $1-x_2$.

Now let the gluon be soft, $x_3\ll1$, at angle $\theta$ to the quark. Then $x_1\approx x_2\approx1$, $1-x_2\approx\frac12x_3(1-\cos\theta)$ and $1-x_1\approx\frac12x_3(1+\cos\theta)$. The product is $\frac14x_3^2\sin^2\theta$, and changing variables gives $\dd x_1\,\dd x_2=\frac12x_3\,\dd x_3\,\dd\cos\theta$. For small $\theta$, where $|\dd\cos\theta|/\sin^2\theta\approx\dd\theta/\theta$, the probability becomes

$$
\dd P\approx\frac{8\alpha_s}{3\pi}\,\frac{\dd x_3}{x_3}\,\frac{\dd\theta}{\theta}.
$$

It diverges for a soft gluon and for a collinear one. This explains both facts stated above. Radiation prefers small angles, so it widens a jet more often than it makes a new one. And a quantity that counts soft or collinear particles cannot be calculated order by order, because the divergences cancel against those of virtual corrections only if such emissions leave the observable unchanged.

## Worked example 1: a three-jet event

At $\sqrt s=30\unit{GeV}$ three jets lie in a plane with angles $150^\circ$, $120^\circ$ and $90^\circ$ between them. Momentum conservation makes a closed triangle, so each energy is proportional to the sine of the angle between the *other* two jets:

$$
x_i=\frac{2\sin\theta_{jk}}{\sin\theta_{12}+\sin\theta_{23}+\sin\theta_{31}}=0.423,\ 0.732,\ 0.845,
$$

that is $6.3$, $11.0$ and $12.7\unit{GeV}$. No calorimeter is needed. Which jet is the gluon? Inserting each choice in the formula gives weights in the ratio $30.2:10.0:4.6$. The least energetic jet is the gluon with probability $67\,\%$. An individual jet cannot be identified with certainty.

How common are such events? Call an event three-jet if every pair of partons has a mass above $\sqrt{0.05\,s}=6.7\unit{GeV}$. Integrating the formula over that region with $\alpha_s=0.14$ gives $26\,\%$ at lowest order. With the looser cut $0.02\,s$ the result is $54\,\%$, a sign that higher orders are then needed.

## Worked example 2: two jets at the LHC

Two jets have $p_T=1000\unit{GeV}$ each and rapidities $0.8$ and $-0.4$, at $\sqrt s=13\unit{TeV}$. Since $E\pm p_z=p_T\,e^{\pm y}$ for massless jets, the momentum fractions of the colliding partons in the [parton model](parton-model.md) are

$$
x_a=\frac{p_T}{\sqrt s}\left(e^{0.8}+e^{-0.4}\right)=0.223,\qquad x_b=\frac{p_T}{\sqrt s}\left(e^{-0.8}+e^{0.4}\right)=0.149 .
$$

The mass of the pair is $\sqrt{x_ax_bs}=2p_T\cosh\frac{1.2}2=2371\unit{GeV}$. The jets reveal the collision between the two partons, which nobody could observe directly.

## What jets have established

- **Quarks have spin one half.** For $e^+e^-\to q\bar q$ the jet axis should follow $1+\cos^2\theta$ around the beam. Mark I measured $1+(0.78\pm0.12)\cos^2\theta$.
- **The gluon exists.** John Ellis, Mary Gaillard and Graham Ross proposed the search for three-jet events in 1976. The TASSO experiment showed a first one, at $27.4\unit{GeV}$, in June 1979, and all four PETRA experiments presented evidence that August. In 1980 the angular distribution favoured spin 1 over spin 0.
- **The coupling runs.** Using jets, the CMS experiment (paper of December 2024) found $\alpha_s=0.1176^{+0.0014}_{-0.0016}$ at the $Z$ mass, and $0.082$ at $1.6\unit{TeV}$.

## Checks

- **Dimensions.** $k_T/E$, $x_i$ and $\Delta R$ are pure numbers. $d_{ij}$ and $d_{i\text B}$ share the unit $\mathrm{GeV^{-2}}$, so they can be compared.
- **Symmetric event.** Three equal angles of $120^\circ$ give $x_i=\frac23$, as they must.
- **No radiation.** For $\alpha_s\to0$ only two back-to-back jets remain.

## Common mistakes

- **"A jet is a quark."** A jet carries no net color, a quark does. The correspondence is approximate and depends on the algorithm and on $R$.
- **"The number of jets is a property of the event."** Change $R$ or the minimum $p_T$, and it changes.
- **Treating quark and gluon jets alike.** In the soft limit a gluon radiates more than a quark by the ratio of their color factors, $3/\frac43=\frac94$, so gluon jets tend to be broader and to contain more particles.
- **Trusting the narrow-jet model at all energies.** It omits the shower, which dominates at high energy.

## Connections

Jets join the free partons of the [parton model](parton-model.md) to the neutral hadrons required by [color](color.md). *Confinement* describes the string whose breaking produces the hadrons. *Perturbative QCD* derives the three-jet formula, *factorization theorems* justify combining it with parton distributions, and *asymptotic freedom* explains why $\alpha_s$ falls. Jets with missing momentum are also a main signature in searches for new particles.
