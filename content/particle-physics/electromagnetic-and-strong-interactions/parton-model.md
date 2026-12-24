---
id: particle-physics/electromagnetic-and-strong-interactions/parton-model
title: Parton model
summary: Description of the nucleon as a collection of free partons carrying momentum fractions, with scaling.
prerequisites: [particle-physics/electromagnetic-and-strong-interactions/deep-inelastic-scattering]
tags: [particle-physics, partons, parton-distributions, sum-rules, quarks]
aliases: [modello a partoni, distribuzioni partoniche]
references:
  - title: Parton (particle physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Parton_(particle_physics)
    license: CC-BY-SA-4.0
    note: Checked Feynman's proposal of 1969, the frame of very large momentum with time dilation, the identification with quarks and gluons, and that distributions are fitted to data.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Deep inelastic scattering](deep-inelastic-scattering.md) shows that an energetic electron bounces off point-like objects inside the proton. The **parton model** turns this observation into a method. It describes a fast proton as a stream of independent constituents, the **partons**, each carrying a share of the momentum. Richard Feynman proposed it in 1969, before it was settled what the constituents were. Today they are identified with quarks, antiquarks and gluons. The model needs one unknown function for each kind of parton, and it says that the same functions can be used for different reactions of the proton with a large momentum transfer.

## The idea in words

Photograph a swarm of bees with a very short flash. The bees interact with one another all the time and steer around their neighbours, but during the flash nothing has time to happen. Each bee is caught at some position with some speed, as if it were alone.

The virtual photon in deep inelastic scattering is such a flash. The constituents of a proton exchange energy and momentum constantly. Seen by an observer for whom the proton moves almost at the speed of light, however, all these internal processes are slowed down by time dilation. The photon is absorbed in a time much shorter than any of them. It meets one constituent that is momentarily free. The other constituents, the spectators, do not notice until later. Only then do the struck parton and the remnants turn into hadrons, too late to change the probability of the collision.

## Precise statement

We use $\hbar=c=1$ and the variables of deep inelastic scattering: $Q^2$ is minus the square of the photon four-momentum $q$, $P$ is the proton four-momentum, $M$ its mass and $x=Q^2/(2P\cdot q)$. In a frame where the proton is very fast:

1. A parton of type $i$ carries the four-momentum $\xi P$, with $0\le\xi\le1$. Its mass and its momentum transverse to the direction of flight are neglected.
2. The mean number of partons of type $i$ with fraction between $\xi$ and $\xi+\dd\xi$ is $f_i(\xi)\,\dd\xi$. The dimensionless function $f_i$ is the **parton distribution function**.
3. The cross section for a hard collision is the sum over partons of $f_i$ times the cross section on a free parton. Probabilities are added, not amplitudes.

The page on deep inelastic scattering derived what follows for electrons. The photon can be absorbed only by a parton with $\xi=x$, and

$$
F_2(x)=x\sum_ie_i^2f_i(x),\qquad F_2=2xF_1,
$$

with $e_i$ the electric charge in units of the proton charge. The structure functions depend on $x$ but not on $Q^2$, which is Bjorken scaling. Below we write $u(x)$, $\bar u(x)$, $d(x)$, $s(x)$ and so on for the distributions $f_i$ in the **proton**, and $g(x)$ for that of the gluons, which have no electric charge.

## When are partons free? An estimate

The picture can be tested with the uncertainty relation. Let the proton have a large momentum $p$. Suppose that it fluctuates into a parton with fraction $\xi$ and a remnant with fraction $1-\xi$, with transverse momenta $\pm k_T$. For a fast particle $E\approx p+m^2/2p$, so if the masses of the two pieces are neglected

$$
\Delta E=\frac{k_T^2}{2\xi p}+\frac{k_T^2}{2(1-\xi)p}-\frac{M^2}{2p}\approx\frac{k_T^2}{2p\,\xi(1-\xi)} ,
$$

where the last form also drops $M^2$. For moderate $\xi$ and $k_T$ of a few hundred MeV the dropped term is as large as the one kept, so this is only an estimate of the order of magnitude. Such a state lasts for about $1/\Delta E$.

For the photon choose the **Breit frame**, in which it carries no energy and has momentum $-Q$ along the axis, against the proton. The struck parton then reverses its motion, from $+Q/2$ to $-Q/2$. Since its initial momentum is $xp$, we have $p=Q/2x$. The photon has wavelength of order $1/Q$, and the parton crosses it in a time $1/Q$. The ratio of the two times is, with $\xi=x$,

$$
\frac{1/\Delta E}{1/Q}=\frac{2pQ\,x(1-x)}{k_T^2}=\frac{Q^2(1-x)}{k_T^2}.
$$

For the event used as an example in deep inelastic scattering, $Q^2=3.89\unit{GeV^2}$ and $x=0.259$. A size of the proton of nearly $1\unit{fm}$ suggests $k_T$ of $0.2$ to $0.3\unit{GeV}$. Even with the larger value the ratio is about 32, so the snapshot is sharp. It becomes blurred when $Q$ is comparable with $k_T$, and also when $x\to1$.

## Sum rules

The distributions are not calculated by the model, but they must respect the quantum numbers of the proton. It has the composition $uud$ in the quark model. Any number of quark-antiquark pairs, called the **sea**, may be added without changing the totals. Therefore

$$
\int_0^1(u-\bar u)\,\dd x=2,\qquad\int_0^1(d-\bar d)\,\dd x=1,\qquad\int_0^1(s-\bar s)\,\dd x=0 .
$$

The differences $u_v=u-\bar u$ and $d_v=d-\bar d$ are the **valence** distributions. The charge comes out as $\tfrac23\cdot2-\tfrac13\cdot1=1$. The shares of momentum must add up to the whole:

$$
\int_0^1x\Big[g+\sum_q(q+\bar q)\Big]\dd x=1 .
$$

**The neutron.** Exchanging $u$ with $d$ turns a proton into a neutron, an almost exact symmetry called [isospin](../symmetries/particle-isospin.md). So the $d$ distribution of the neutron is $u(x)$, and its $u$ distribution is $d(x)$. With charges squared $\tfrac49$ and $\tfrac19$,

$$
\frac{F_2^p}x=\tfrac49(u+\bar u)+\tfrac19(d+\bar d+s+\bar s),\qquad\frac{F_2^n}x=\tfrac49(d+\bar d)+\tfrac19(u+\bar u+s+\bar s).
$$

Because all distributions are positive, the ratio is bounded: $\tfrac14\le F_2^n/F_2^p\le4$. Neutron data come from deuterium, after subtracting the proton and correcting for nuclear effects. The ratio is close to 1 at small $x$, where the sea dominates, and falls as $x$ grows, because at large $x$ the struck parton is more often a $u$ quark. Measurements reach about $0.45$ at $x\approx0.8$, still well above the lower limit.

## Worked example: a model proton

The functions below are a simple illustration, not a fit to data. They have the features of real distributions at $Q^2$ of a few $\mathrm{GeV^2}$:

$$
xu_v=3.963\,x^{0.7}(1-x)^3,\quad xd_v=2.328\,x^{0.7}(1-x)^4,\quad x\bar u=x\bar d=0.2(1-x)^7,\quad xs=x\bar s=0.1(1-x)^7 .
$$

The first two constants are fixed by the number sum rules. For example $\int_0^1x^{-0.3}(1-x)^3\,\dd x=0.5047$, and $2/0.5047=3.963$.

**Momentum.** Integrating, valence $u$ quarks carry $0.298$ of the proton momentum and valence $d$ quarks $0.123$. The sea has $4\times0.025+2\times0.0125=0.125$. The quarks and antiquarks together have $0.546$. The remaining $0.454$ must belong to partons that the photon does not see: the gluons. With $xg=C(1-x)^5$ this fixes $C=6\times0.454=2.73$.

![Left: momentum-weighted distributions of the model proton; valence u quarks peak near x = 0.19 and lie above valence d quarks, while sea antiquarks and gluons, drawn divided by four, are concentrated at small x. Right: the structure function F₂ of proton and neutron computed from them, and their difference](../../../figures/particle-physics/electromagnetic-and-strong-interactions/parton-distributions-and-f2.svg)

**Structure functions.** At $x=0.25$ the model gives $xu_v=0.633$, $xd_v=0.279$, $x\bar u=0.0267$ and $xs=0.0133$, so

$$
F_2^p=\tfrac49(0.633+0.053)+\tfrac19(0.279+0.053+0.027)=0.345 ,\qquad F_2^n=0.227,
$$

with ratio $0.66$.

**From data back to partons.** The argument can be run in reverse without a model. If strange quarks are neglected and $\epsilon_u$, $\epsilon_d$ are the momentum fractions of $u+\bar u$ and $d+\bar d$, then $\int F_2^p\,\dd x=\tfrac49\epsilon_u+\tfrac19\epsilon_d$ and $\int F_2^n\,\dd x=\tfrac19\epsilon_u+\tfrac49\epsilon_d$. The values quoted from the early measurements were about $0.18$ and $0.12$. Solving gives $\epsilon_u=0.36$, $\epsilon_d=0.18$, and $0.46$ is missing. This was an early sign of gluons.

## A sum rule that fails in an instructive way

Subtracting the two structure functions and using the number rules,

$$
\int_0^1\frac{F_2^p-F_2^n}x\,\dd x=\frac13+\frac23\int_0^1(\bar u-\bar d)\,\dd x .
$$

If the sea had as many $\bar u$ as $\bar d$, the result would be $\tfrac13$, as in our model. The NMC experiment at CERN found $0.235\pm0.026$ at $Q^2=4\unit{GeV^2}$. So the proton contains about $0.15$ more $\bar d$ than $\bar u$. The assumption of a symmetric sea fails, not the parton model.

## Checks

- **Three quarks at rest.** If the proton were just three free quarks sharing the momentum equally, $u=2\,\delta(x-\tfrac13)$ and $d=\delta(x-\tfrac13)$. The sum rules hold, with no momentum left for gluons. $F_2$ would be a single spike at $x=\tfrac13$. Interactions smear the spike, and radiation of gluons and pairs fills the region of small $x$.
- **Charges.** Neutrinos see quarks without weighting them by electric charge. For a target with equal numbers of protons and neutrons, and neglecting strange quarks, the electron structure function should be $\tfrac12(\tfrac49+\tfrac19)=\tfrac5{18}$ of the neutrino one. The observed ratio is close to this, which supports the charges $\tfrac23$ and $-\tfrac13$.
- **Dimensions.** $f_i$, $x$ and $F_2$ are pure numbers, so an exactly scaling $F_2$ can contain no energy scale.

## Common mistakes and limits

- **Treating $f_i(x)$ as a probability.** It is a density of number. The integral of $u$ alone diverges in the example, because the sea contains unlimited numbers of very soft partons. Only $\int xf_i\,\dd x$ and the valence integrals are finite.
- **Saying that the proton is three quarks.** Three is the *net* number. Nearly half of the momentum is carried by gluons.
- **Forgetting the frame.** The interpretation of $x$ as a momentum fraction belongs to a frame where the proton is fast. In the rest frame, $x$ is still defined by $Q^2$ and the energy transfer.
- **Expecting exact scaling.** A quark can radiate a gluon before it is struck. The distributions then depend slowly on $Q^2$: partons shift towards small $x$ as the resolution grows. *Quantum chromodynamics* predicts this change by perturbation theory, but not the starting shape, which in practice is fitted to data.
- **Extending it to soft collisions.** The method requires a large momentum transfer.

## Connections

The model rests on the kinematics and the structure functions of [deep inelastic scattering](deep-inelastic-scattering.md). Because the distributions belong to the proton and not to the probe, those measured with electrons can be used to predict collisions of two protons, where a quark of one annihilates an antiquark of the other or two gluons scatter. *Factorization theorems* give this statement its precise form, and *jets* are the visible trace of the scattered partons. The missing half of the momentum belongs to the carriers of *color*. That quarks behave as free at short distances is explained by *asymptotic freedom*, and that they never leave the proton by *confinement*.
