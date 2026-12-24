---
id: quantum-field-theory/quantum-chromodynamics/chiral-symmetry
title: Chiral symmetry
summary: Approximate symmetry of massless quarks that is spontaneously broken in QCD, giving light pions.
prerequisites: [quantum-field-theory/quantum-chromodynamics/perturbative-qcd]
tags: [quantum-field-theory, qcd, chiral-symmetry, pions, spontaneous-symmetry-breaking]
aliases: [simmetria chirale, rottura della simmetria chirale]
references:
  - title: Chiral symmetry breaking
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chiral_symmetry_breaking
    license: CC-BY-SA-4.0
    note: Checked the size of the quark condensate, the pion decay constant, the role of Nambu, the 1968 paper of Gell-Mann, Oakes and Renner, and the small share of quark masses in the nucleon mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The pion weighs about one seventh of a proton, although both are made of the same light quarks and held together by the same force. The explanation is a symmetry that is hard to see in the spectrum of hadrons. A massless quark that spins in the direction of its motion and one that spins the opposite way do not mix when they emit or absorb gluons. They could be relabelled independently, and this freedom is called **chiral symmetry**. The vacuum of quantum chromodynamics (QCD) does not respect it: it is filled with quark–antiquark pairs that tie the two kinds together. Changing the orientation of these pairs costs little energy, and the corresponding waves are the pions.

The picture to keep in mind is a magnet. Its laws do not prefer a direction, but the magnet has one, and slow changes of the direction from place to place are waves of low energy. The masses of the quarks act like a weak external field that selects the direction.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. Quark masses are given in the $\overline{\text{MS}}$ scheme at the scale $2\unit{GeV}$: the value of a quark mass depends on such a choice.

## Left and right quarks

The matrix $\gamma^5 = i\gamma^0\gamma^1\gamma^2\gamma^3$ anticommutes with every $\gamma^\mu$ and has square 1. The projections

$$
q_L = \tfrac12(1 - \gamma^5)\,q, \qquad q_R = \tfrac12(1 + \gamma^5)\,q
$$

split a quark field $q$ into a **left-handed** and a **right-handed** part, $q = q_L + q_R$. For a massless quark they describe particles with spin opposite to, or along, the momentum. Moving $\gamma^5$ through one $\gamma^\mu$ changes its sign, and $\bar q = q^\dagger\gamma^0$ contains one $\gamma^0$. Hence

$$
\bar q\gamma^\mu q = \bar q_L\gamma^\mu q_L + \bar q_R\gamma^\mu q_R, \qquad
\bar qq = \bar q_Lq_R + \bar q_Rq_L .
$$

Terms with one gamma matrix keep the two parts separate, and terms without one connect them. The quark part of the QCD Lagrangian is $\bar q(i\gamma^\mu D_\mu - \mathsf M)q$, with $D_\mu$ the covariant derivative that contains the gluon field and $\mathsf M$ the matrix of quark masses. So the coupling to gluons preserves handedness, and only the mass term mixes left and right.

## The symmetry group

Take the two lightest quarks as a column $q = (u, d)$, and set their masses to zero. Then

$$
q_L \to U_Lq_L, \qquad q_R \to U_Rq_R
$$

leaves the Lagrangian unchanged for any two independent unitary $2\times2$ matrices. Gluons do not distinguish flavours, so $D_\mu$ commutes with these matrices. Apart from phases, the group is $\mathrm{SU(2)}_L\times\mathrm{SU(2)}_R$, with $3 + 3 = 6$ generators. By [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md) there are six conserved currents, usually combined as

$$
V^{a\mu} = \bar q\gamma^\mu\frac{\sigma^a}2q, \qquad A^{a\mu} = \bar q\gamma^\mu\gamma^5\frac{\sigma^a}2q ,
$$

with $\sigma^a$ the Pauli matrices and $a = 1, 2, 3$. The **vector** transformations rotate left and right together, $U_L = U_R$; they are [isospin](../../particle-physics/symmetries/particle-isospin.md). The **axial** ones rotate them in opposite directions.

**With masses.** Using the Dirac equation $i\gamma^\mu D_\mu q = \mathsf Mq$ for $q$ and its adjoint, and equal masses $m$ for $u$ and $d$, one finds

$$
\partial_\mu V^{a\mu} = 0, \qquad \partial_\mu A^{a\mu} = 2im\,\bar q\gamma^5\frac{\sigma^a}2q .
$$

In the second equation the derivatives of $\bar q$ and of $q$ add instead of cancelling, because $\gamma^\mu\gamma^5 = -\gamma^5\gamma^\mu$. The axial symmetry is approximate, and good if $m$ is small compared with the scale of a few hundred MeV at which the strong coupling becomes large. The average mass is $m = \frac12(m_u + m_d) \approx 3.4\unit{MeV}$.

**The phases.** The common phase of all quarks gives the conserved baryon number. The opposite phase for $q_L$ and $q_R$ is a symmetry of the classical Lagrangian, but not of the quantum theory. This *anomaly* is why no fourth light meson exists: the $\eta'$, the natural candidate when the strange quark is included, has a mass of $958\unit{MeV}$.

## The vacuum breaks the symmetry

If the vacuum were invariant under all six transformations, every massive hadron would have a partner of opposite parity and nearly equal mass, because an axial charge changes parity. Such pairs are not seen. The $\rho$ meson, spin 1 and negative parity, has a mass of $775\unit{MeV}$, while the $a_1$, spin 1 and positive parity, lies near $1230\unit{MeV}$. Isospin multiplets, in contrast, are very clear: proton and neutron differ by $1.3\unit{MeV}$.

The vacuum therefore keeps the vector transformations and breaks the axial ones. The sign of this is a nonzero mean value, the **quark condensate**

$$
\langle\bar uu\rangle = \langle\bar dd\rangle = -\Sigma, \qquad \Sigma \approx (270\unit{MeV})^3 .
$$

Because $\bar qq$ joins $q_L$ with $q_R$, it is unchanged for $U_L = U_R$ and not otherwise. The number of broken generators is $6 - 3 = 3$. By the *Goldstone theorem* there is one massless boson for each. They have spin 0 and, like the axial charges, negative parity and isospin 1. These are the properties of $\pi^+$, $\pi^0$ and $\pi^-$. No finite order of perturbation theory produces the condensate for massless quarks, since the interaction with gluons never joins left to right. Yoichiro Nambu introduced the idea in particle physics around 1960, before quarks were proposed.

## The mass of the pion

**Energy of a tilted vacuum.** Rotate the vacuum by the axial transformation $q \to e^{i\varphi\gamma^5\sigma^3/2}q$. Since $(\gamma^5\sigma^3)^2 = 1$ and $\bar q$ acquires the same exponential, the product turns by $\varphi$: $\bar qq \to \cos\varphi\,\bar qq + i\sin\varphi\,\bar q\gamma^5\sigma^3q$. The second term has no mean value in the original vacuum. For massless quarks the energy does not depend on $\varphi$. The mass term adds the energy density $m_u\bar uu + m_d\bar dd$, whose mean value, to first order in the masses, is

$$
\mathcal E(\varphi) = -(m_u + m_d)\,\Sigma\cos\varphi .
$$

The masses select $\varphi = 0$, as in the left panel of the figure.

**From the angle to a field.** Let $\varphi$ vary slowly in space and time, $\varphi(x) = \pi^0(x)/f$. The constant $f$, a mass, is defined so that the kinetic term is $\frac12\partial_\mu\pi^0\partial^\mu\pi^0 = \frac12f^2\partial_\mu\varphi\,\partial^\mu\varphi$. By Noether's theorem the axial current is then $f\,\partial^\mu\pi^0$ up to a sign, so $f$ also measures how strongly this current creates a pion. This fixes it by experiment, through the decay $\pi^+ \to \mu^+\nu_\mu$: $f \approx 92\unit{MeV}$, the **pion decay constant**. Expanding the energy,

$$
\mathcal E = \text{const} + \frac{(m_u + m_d)\Sigma}{2f^2}\,(\pi^0)^2 + \dots
$$

and comparing with $\frac12M_\pi^2(\pi^0)^2$ gives the **Gell-Mann–Oakes–Renner relation**

$$
f^2M_\pi^2 = (m_u + m_d)\,\Sigma .
$$

The *square* of the pion mass is proportional to the quark mass. For an ordinary hadron the mass itself changes linearly and starts from a large value.

![Left: energy density of the vacuum against the chiral angle; flat for massless quarks, dashed, and with a single minimum at zero for massive ones, solid. Right: squared meson mass against the sum of the masses of its quarks; a straight line through the origin and the pion at 135 MeV, dashed, passes close to the kaon at 495 MeV, square](../../../figures/quantum-field-theory/quantum-chromodynamics/pion-mass-and-condensate.svg)

## Worked example: numbers

*Lattice QCD* provides averages: $m = 3.387\unit{MeV}$ for the light quarks, $m_s = 92.4\unit{MeV}$ for the strange one, and $f = 130.2/\sqrt2 = 92.1\unit{MeV}$. Without electromagnetic effects and for $m_u = m_d$ the meson masses are $M_\pi = 135.0\unit{MeV}$ and $M_K = 494.6\unit{MeV}$.

**The condensate.** From the relation,

$$
\Sigma = \frac{f^2M_\pi^2}{2m} = \frac{(92.07)^2(135.0)^2}{6.774}\unit{MeV^3} = 2.28\times10^7\unit{MeV^3} = (284\unit{MeV})^3 .
$$

The relation is exact only for $m \to 0$. In that limit lattice calculations find that $f$ is smaller by a factor 1.062, that is $86.7\unit{MeV}$. With this value $\Sigma = (272\unit{MeV})^3$, in agreement with the direct lattice result $(272 \pm 5\unit{MeV})^3$.

**The kaon.** The kaon contains a light and a strange quark. If the strange quark is also considered light, the same argument gives $M_K^2/M_\pi^2 = (m + m_s)/2m$. The prediction is

$$
M_K = 135.0\unit{MeV}\times\sqrt{\frac{95.8}{6.774}} = 508\unit{MeV},
$$

2.6% above the actual value, although $m_s$ is 27 times $m$. Had the masses themselves, not their squares, been proportional to the quark masses, the result would have been $1.91\unit{GeV}$.

**The nucleon.** Its mass is $939\unit{MeV}$, while three light quarks weigh about $10\unit{MeV}$. Most of the mass is energy of the quark and gluon fields and would remain with $m = 0$.

## Checks

- **Dimensions.** $f^2M_\pi^2$ has mass dimension 4. A quark field has dimension $\frac32$, so $\Sigma$ has 3 and $m\Sigma$ has 4.
- **Symmetric limit.** For $m_u + m_d \to 0$, $M_\pi \to 0$: a massless Goldstone boson.
- **No condensate.** If $\Sigma$ vanished, the term linear in $m$ would be absent, and light quarks alone would give no reason for light pions.

## Common mistakes and limits

- **Confusing chirality with helicity.** Helicity is the projection of the spin on the momentum. The two agree for massless particles. For a massive one helicity depends on the observer, and chirality is not conserved.
- **Saying that light quarks explain light pions.** The nucleon and the $\rho$ contain the same quarks. The broken symmetry is essential.
- **Attributing the quark masses to the condensate.** The masses $m_u$ and $m_d$ in the Lagrangian come from the *Higgs mechanism* and break the symmetry explicitly. The condensate breaks it spontaneously and is responsible for much of the mass of the nucleon.
- **Mixing conventions.** Many papers use $f_\pi = 130\unit{MeV}$, larger by $\sqrt2$. The values of $m$ and $\Sigma$ depend on scheme and scale; their product does not.
- **Extending it to heavy quarks.** The charm quark, with a mass above $1\unit{GeV}$, is not light on the scale of the strong interaction, and mesons such as the $D$ are not Goldstone bosons.
- **Temperature.** The condensate is a property of the cold vacuum. It falls rapidly at temperatures around $1.8\times10^{12}\unit{K}$, where lattice calculations find that hadrons dissolve gradually into a quark–gluon plasma.

## Connections

The symmetry is read off the Lagrangian of [perturbative QCD](perturbative-qcd.md), but its breaking lies beyond perturbation theory. *Chiral Lagrangians* turn the field $\varphi(x)$ into a systematic theory of pions at low energy, and *chiral anomalies* explain the missing fourth boson and the decay $\pi^0 \to \gamma\gamma$. The *flavour SU(3)* of hadrons is the vector part of the same symmetry with three quarks.
