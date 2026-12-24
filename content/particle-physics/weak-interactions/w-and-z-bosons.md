---
id: particle-physics/weak-interactions/w-and-z-bosons
title: W and Z bosons
summary: The massive mediators of the weak interaction, their couplings and discovery.
prerequisites: [particle-physics/weak-interactions/v-minus-a-structure]
tags: [particle-physics, weak-interaction, gauge-bosons, neutral-currents, collider-physics]
aliases: [bosoni W e Z, bosoni intermedi, bosoni vettori intermedi]
references:
  - title: W and Z bosons
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/W_and_Z_bosons
    license: CC-BY-SA-4.0
    note: Checked the measured branching fractions of the W and the Z, the neutral currents seen by Gargamelle in 1973 and the 1983 discoveries.
  - title: Memories from the W Boson Discovery
    author: Claudia-Elisabeth Wulz
    url: https://arxiv.org/abs/2307.02921
    license: CC-BY-4.0
    note: Checked the collider energy of 540 GeV, the numbers of W events in UA1 and UA2, the first mass values and the 1984 Nobel Prize.
  - title: Measurement of the Drell-Yan forward-backward asymmetry and of the effective leptonic weak mixing angle
    author: CMS Collaboration
    url: https://arxiv.org/abs/2408.07622
    license: CC-BY-4.0
    note: "Source of the effective weak mixing angle, 0.23152 measured and 0.23155 from the global electroweak fit."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fermi's contact interaction works at low energy and announces its own failure at high energy. The repair is to let the two weak currents exchange a particle. Three such particles exist: the charged $W^+$ and $W^-$ and the neutral $Z$. They have spin 1, like the photon, but the $W$ is 86 times and the $Z$ 97 times as heavy as a proton. Their mass explains why the weak force is weak and short-ranged. Their decays give one of the cleanest results of particle physics: there are three kinds of light neutrino.

## The idea in words

When a muon decays, it does not turn directly into three particles. It turns into a neutrino and emits a $W^-$, which then becomes an electron and an antineutrino. The energy released is about a thousandth of what a real $W$ needs, so this $W$ is **virtual**: it exists only as a disturbance of its field, over a distance of order $1/M_W$. Seen from far away, the two ends of the exchange merge into one point, and Fermi's picture returns.

A $W$ carries electric charge, so it changes the identity of the particle that emits it: $\mu^-$ into $\nu_\mu$, $d$ quark into $u$ quark. This is a **charged current**. The $Z$ is neutral and leaves the particle as it is: a neutrino can bounce off an electron and both remain what they were. This is a **neutral current**. The Gargamelle bubble chamber at CERN found it in neutrino reactions in 1973, before anyone had produced a $Z$.

![Left: muon decay as a contact interaction and as the exchange of a W boson with coupling g at each end. Right: calculated cross section for electron-positron annihilation into hadrons near the Z, for two (dotted), three (solid) and four (dashed) light neutrinos; the peak falls from 47.6 to 41.4 and 36.4 nb](../../../figures/particle-physics/weak-interactions/w-exchange-and-z-line-shape.svg)

## Precise statement

We use $\hbar=c=1$ and the matrices $\gamma^\mu$, $\gamma^5$ and the projectors $P_{L}=\frac12(1-\gamma^5)$, $P_R=\frac12(1+\gamma^5)$ of [V-A structure](v-minus-a-structure.md). The factor attached to each emission or absorption is

$$
W:\ \frac{g}{\sqrt2}\,\gamma^\mu P_L,\qquad\qquad Z:\ \frac{g}{\cos\theta_W}\,\gamma^\mu\left(g_LP_L+g_RP_R\right),
$$

up to a common phase. Here $g$ is the dimensionless weak coupling and $\theta_W$ is the **weak mixing angle**. For a fermion of charge $Q$ (in units of the proton charge $e$),

$$
g_L=T_3-Q\sin^2\theta_W,\qquad g_R=-Q\sin^2\theta_W .
$$

$T_3$ is a label called weak isospin. It is $+\frac12$ for neutrinos and for the $u,c,t$ quarks, and $-\frac12$ for charged leptons and for the $d,s,b$ quarks. The $W$ couples only to left-chiral fields. The $Z$ also couples to right-chiral ones, provided that they are charged.

The electroweak theory, treated in quantum field theory, relates these numbers. At lowest order,

$$
e=g\sin\theta_W,\qquad M_W=M_Z\cos\theta_W .
$$

| | mass (GeV) | total width $\Gamma$ (GeV) | charge | spin |
|---|---|---|---|---|
| $W^\pm$ | $80.362\pm0.008$ | $2.14\pm0.05$ | $\pm1$ | 1 |
| $Z$ | $91.188\pm0.002$ | $2.4955\pm0.0023$ | $0$ | 1 |

The masses give $\sin^2\theta_W=1-M_W^2/M_Z^2=0.2233$. The couplings measured in $Z$ decays give $0.2315$. The two differ by a few percent because quantum corrections enter them differently; we use the second value for couplings.

## From W exchange to the Fermi constant

A virtual boson of mass $M$ with four-momentum $q$ contributes a factor $1/(M^2-q^2)$ to the amplitude. For $|q^2|\ll M^2$ this is the constant $1/M^2$, and a constant in momentum space is a contact in ordinary space. In general the range is about $1/M$: with $0.1973\unit{GeV\,fm}=1$, it is $0.0025\unit{fm}$ for the $W$.

Each vertex is $\frac{g}{\sqrt2}\gamma^\mu\frac{1-\gamma^5}{2}=\frac{g}{2\sqrt2}\gamma^\mu(1-\gamma^5)$. Two vertices and the exchange give $\frac{g^2}{8M_W^2}$ times the product of two V-A currents. In [Fermi theory](fermi-theory.md) the factor in the same place is $G_F/\sqrt2$, so

$$
\frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2}\quad\Rightarrow\quad g=\left(\frac{8\,G_FM_W^2}{\sqrt2}\right)^{1/2}=0.653 .
$$

Then $e=g\sin\theta_W=0.314$, or $\alpha=e^2/4\pi\approx1/127$. The value at low energy is $1/137$. The difference is real: the electric coupling grows slowly with energy.

## How the bosons decay

A boson at rest decays into a fermion and an antifermion with four-momenta $k$ and $k'$. Neglect their masses, so that $M^2=(k+k')^2=2k\cdot k'$. The amplitude is a coupling $c$ times $\epsilon_\mu j^\mu$, where $\epsilon_\mu$ is the polarization of the boson and $j^\mu$ the current of the pair for one chirality.

In the rest frame $j^0=0$ because the current is conserved, and $\vec j$ is a vector. Its squared length follows from the sum over fermion spins, which turns products of fields into a trace; the projector supplies a factor $\frac12$. With $\gamma^\mu k'_\nu\gamma^\nu\gamma_\mu=-2k'_\nu\gamma^\nu$ we find

$$
|\vec j|^2=-\tfrac12\mathrm{Tr}\left(k_\rho\gamma^\rho\,\gamma^\mu\,k'_\nu\gamma^\nu\,\gamma_\mu\right)=4\,k\cdot k'=2M^2 .
$$

An unpolarized boson points in any of three directions with equal probability, so the average of $|\vec\epsilon\cdot\vec j|^2$ is $2M^2/3$. For two massless particles the rate is $\Gamma=\overline{|\mathcal M|^2}/(16\pi M)$, hence

$$
\Gamma=\frac{c^2M}{24\pi}\quad\text{for each chirality.}
$$

For the $W$, $c^2=g^2/2$. For the $Z$, $c^2=(g/\cos\theta_W)^2(g_L^2+g_R^2)$. Eliminating $g$ in favour of $G_F$,

$$
\Gamma(W\to\ell\nu)=\frac{G_FM_W^3}{6\sqrt2\,\pi},\qquad\Gamma(Z\to f\bar f)=N_c\,\frac{G_FM_Z^3}{3\sqrt2\,\pi}\left(g_L^2+g_R^2\right).
$$

$N_c$ is 1 for leptons and 3 for quarks, which come in three colours. Gluon emission raises the quark widths by a factor of about $1.04$.

## Worked example 1: the width of the W

The formula gives $\Gamma(W\to e\nu)=227\unit{MeV}$. The $W$ can decay into three lepton pairs and into $u$ or $c$ with a lighter antiquark, two pairs in three colours. The top quark is too heavy. This makes $3+6\times1.038=9.2$ equal shares: a total of $2.09\unit{GeV}$, compatible with the measured $2.14\pm0.05\unit{GeV}$. Hadrons should take $67.5\,\%$; the measured fraction is $(67.60\pm0.27)\,\%$. The lifetime is $\hbar/\Gamma\approx3\times10^{-25}\unit{s}$.

## Worked example 2: counting neutrinos

With $\sin^2\theta_W=0.23155$:

| channel | $g_L$ | $g_R$ | width each (MeV) | number |
|---|---|---|---|---|
| $\nu\bar\nu$ | $0.500$ | $0$ | $165.9$ | 3 |
| $e,\mu,\tau$ | $-0.268$ | $0.232$ | $83.4$ | 3 |
| $u,c$ | $0.346$ | $-0.154$ | $296.0$ | 2 |
| $d,s,b$ | $-0.423$ | $0.077$ | $381.5$ | 3 |

The sum is $2484\unit{MeV}$, within $0.5\,\%$ of the measured $2495.5\unit{MeV}$. Neutrinos escape unseen, but they shorten the life of the $Z$ and lower its peak, as the figure shows. A fourth light neutrino would raise the sum to $2650\unit{MeV}$, more than sixty standard deviations away from the measurement. Experiments at the LEP collider found the ratio of invisible to charged-lepton widths to be $5.943\pm0.016$. Dividing by $165.9/83.4=1.989$ gives $2.99$ neutrinos. "Light" here means lighter than $M_Z/2$.

## The discovery

Making a $W$ needs a quark and an antiquark with a joint energy of $80\unit{GeV}$. CERN turned its proton synchrotron into a proton–antiproton collider with $540\unit{GeV}$ in the centre of mass, so each of the two must carry on average a fraction $80.4/540\approx0.15$ of its parent's momentum. In $W\to e\nu$ the neutrino leaves no trace. The signature is an electron with a large momentum across the beam, up to about $M_W/2\approx40\unit{GeV}$, balanced by nothing visible.

In January 1983 the UA1 experiment reported six such events and UA2 four. The first masses were $81\pm5$ and $80^{+10}_{-6}\unit{GeV}$. The $Z$, seen as pairs of energetic leptons, followed within months. Carlo Rubbia and Simon van der Meer received the 1984 Nobel Prize in Physics.

## Checks

- **Dimensions.** $G_FM^3$ has dimension $-2+3=1$, an energy, as a width must.
- **Low energy.** For $M_W\to\infty$ with $g/M_W$ fixed, the lowest-order contact theory holds at every energy.
- **Vanishing mixing.** For $\sin\theta_W\to0$ we get $M_W=M_Z$, $g_R=0$ and $e=0$: the $Z$ becomes a third, purely left-handed partner of the $W^\pm$.

## Common mistakes

- **"The weak coupling is small."** $g$ is about twice $e$. The weakness at low energy comes from $1/M_W^2$.
- **"The Z is a heavy photon."** The photon couples to charge and equally to both chiralities. The $Z$ also couples to neutrinos, and unequally to left and right.
- **"A nucleus must have 80 GeV to emit a W."** The $W$ in beta decay is virtual. It is never observed as a particle.
- **Reading the width as an experimental error.** The $Z$ mass is known to $2\unit{MeV}$, although the resonance is $2.5\unit{GeV}$ broad.
- **Expecting exact agreement.** The formulas are of lowest order; corrections at the percent level involve the top quark and the Higgs boson.

## Connections

This page completes the programme of [Fermi theory](fermi-theory.md) and [V-A structure](v-minus-a-structure.md), using widths from [particle decays](../overview/particle-decays.md). A mass for a gauge boson needs an explanation, given by the *Higgs mechanism*, while the *Standard Model gauge group* explains the couplings. The $W$ also joins quarks of different generations, with strengths collected in the *CKM matrix*.
