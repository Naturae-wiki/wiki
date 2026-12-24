---
id: particle-physics/symmetries/quark-model
title: Quark model
summary: Classification of hadrons as bound states of quarks, mesons as quark-antiquark and baryons as three quarks.
prerequisites: [particle-physics/symmetries/flavor-su3]
tags: [particle-physics, quarks, hadrons, mesons, baryons]
aliases: [modello a quark, modello a quark costituenti]
references:
  - title: Quark model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quark_model
    license: CC-BY-SA-4.0
    note: Checked the 1964 proposals of Gell-Mann and Zweig, the P and C rules for mesons, the 56 symmetric spin-flavor states, the color argument for the Delta++ and the list of exotic hadrons.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

More than a hundred strongly interacting particles, the **hadrons**, are known. The quark model says that they are not elementary: each is a bound state of a few spin-$\tfrac12$ constituents, the quarks. Two recipes cover almost all of them. A **meson** is a quark and an antiquark, $q\bar q$; a **baryon** is three quarks, $qqq$. From the flavors, spins and orbital motion of the constituents one reads off the charge, strangeness, spin and parity of the hadron, much as the periodic table follows from the quantum numbers of electrons in atoms.

Murray Gell-Mann and George Zweig proposed the model independently in 1964, to explain why hadrons appear in the patterns of [flavor SU(3)](flavor-su3.md). Symmetry alone allows many multiplets; the quark model explains why only a few of them are occupied by the light hadrons.

## The rules

Every quark has spin $\tfrac12$ and baryon number $B = \tfrac13$; every antiquark has spin $\tfrac12$ and $B = -\tfrac13$. A meson then has $B = 0$ and a baryon $B = 1$. Five flavors form hadrons: $u$ and $c$ with charge $+\tfrac23$, and $d$, $s$ and $b$ with charge $-\tfrac13$, in units of the elementary charge. The top quark normally decays before it can bind.

Three angular momenta, all measured in units of $\hbar$, describe the motion: the total quark spin $S$, the orbital angular momentum $L$ of the constituents, and their sum, the spin $J$ of the hadron. The rules for adding them are those of [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md). (Here $S$ is a spin, not the strangeness.)

The quarks in this picture are **constituent quarks**: effective particles with a mass of about a third of a baryon's. They are heavier than the $u$ and $d$ quarks that appear in the equations of the strong interaction, whose masses are a few $\mathrm{MeV}$, because they include the energy of the surrounding field.

## Mesons

Two spins one half give $S = 0$ or $S = 1$, and $J$ runs from $|L-S|$ to $L+S$. Two discrete quantum numbers follow.

**Parity.** Reflecting space gives the orbital factor $(-1)^L$. A fermion and its antifermion have opposite [intrinsic parity](intrinsic-parity.md), which gives one more minus sign:

$$
P = (-1)^{L+1} .
$$

**Charge conjugation.** If the quark and antiquark have the same flavor, the meson can be an eigenstate of [charge conjugation](charge-conjugation.md). Exchanging particle and antiparticle amounts to exchanging their positions, a factor $(-1)^L$, and their spins, a factor $(-1)^{S+1}$ (the triplet is symmetric, the singlet antisymmetric), with one more minus sign because fermions anticommute:

$$
C = (-1)^L\,(-1)^{S+1}\,(-1) = (-1)^{L+S} .
$$

The lowest states are then:

| $L$ | $S$ | $J^{PC}$ | Light examples |
|---|---|---|---|
| 0 | 0 | $0^{-+}$ | $\pi$, $K$, $\eta$, $\eta'$ |
| 0 | 1 | $1^{--}$ | $\rho$, $K^*$, $\omega$, $\phi$ |
| 1 | 0 | $1^{+-}$ | $b_1(1235)$ |
| 1 | 1 | $0^{++}, 1^{++}, 2^{++}$ | $a_2(1320)$ for $2^{++}$ |

(Only the neutral, flavorless members have a definite $C$.) With three light flavors, each line holds $3\times3 = 9$ mesons, an octet and a singlet. The table is also restrictive: combinations such as $0^{--}$, $0^{+-}$ and $1^{-+}$ never appear, whatever $L$ and $S$ are. A meson with one of these values cannot be a plain $q\bar q$ state.

## Baryons and the need for color

Consider $\Delta^{++} = uuu$ with spin $\tfrac32$. In the state of maximum spin component all three quarks have spin up. The lowest state should have no orbital motion, so its spatial part is symmetric. Flavor, spin and space are then all symmetric under the exchange of two quarks. But quarks are fermions, and the total state must be antisymmetric. The way out is a further label, **color**, which takes three values. The color part of every baryon is totally antisymmetric, and so the rest must be totally **symmetric**:

$$
\underbrace{\psi_\text{color}}_{\text{antisymmetric}}\times\underbrace{\psi_\text{flavor}\,\psi_\text{spin}\,\psi_\text{space}}_{\text{symmetric}} .
$$

For $L = 0$ this fixes the light baryons. A quark with three flavors and two spin directions has $6$ states. The number of totally symmetric combinations of three objects with six states each is

$$
\frac{6\cdot7\cdot8}{3!} = 56 .
$$

Spin and flavor share this symmetry in two ways. If both are symmetric, the spin is $\tfrac32$ (four components) and the flavor multiplet is the decuplet: $4\times10 = 40$ states. If both have mixed symmetry, the spin is $\tfrac12$ and the flavor multiplet is an octet; the two mixed octets of flavor and the two mixed spin doublets combine into one symmetric product: $2\times8 = 16$ states. Since $40 + 16 = 56$, nothing is left over. This is why the lightest baryons are exactly one spin-$\tfrac12$ octet and one spin-$\tfrac32$ decuplet, and why there is no $uuu$ particle of spin $\tfrac12$ among them. (With orbital motion such states do exist, at higher mass.)

## Worked example: magnetic moments

A stricter test uses the wave functions themselves. A quark of flavor $q$ with spin up has a magnetic moment $\mu_q$, and with spin down $-\mu_q$; with $L = 0$ the moments of the quarks add up to the moment of the baryon.

**The proton.** The two $u$ quarks are in a symmetric flavor state, so their spins must also be symmetric: they form spin $1$. Adding the $d$ quark to make total spin $\tfrac12$, component $+\tfrac12$, the Clebsch-Gordan coefficients give

$$
|p\uparrow\rangle = \sqrt{\tfrac23}\;|(uu)_{1,+1}\rangle|d\downarrow\rangle - \sqrt{\tfrac13}\;|(uu)_{1,0}\rangle|d\uparrow\rangle .
$$

The subscripts are the spin and spin component of the pair. (Making this state symmetric under all exchanges does not alter the result.) In the first term the pair contributes $2\mu_u$ and the $d$ quark $-\mu_d$; in the second the pair contributes zero and the $d$ quark $+\mu_d$. Weighting by the probabilities,

$$
\mu_p = \tfrac23(2\mu_u - \mu_d) + \tfrac13\mu_d = \tfrac43\mu_u - \tfrac13\mu_d .
$$

The neutron follows by exchanging $u$ and $d$: $\mu_n = \tfrac43\mu_d - \tfrac13\mu_u$.

**A parameter-free ratio.** For a pointlike spin-$\tfrac12$ particle of charge $Q_qe$ and mass $m_q$, the moment is $\mu_q = Q_q e\hbar/(2m_q)$. If $m_u = m_d$, then $\mu_u = -2\mu_d$, and

$$
\frac{\mu_n}{\mu_p} = \frac{\tfrac43\mu_d + \tfrac23\mu_d}{-\tfrac83\mu_d - \tfrac13\mu_d} = \frac{2}{-3} = -\frac23 .
$$

The measured moments are $\mu_p = 2.793\,\mu_N$ and $\mu_n = -1.913\,\mu_N$, where $\mu_N = e\hbar/(2m_p) = 5.051\times10^{-27}\unit{J/T}$ is the nuclear magneton. Their ratio is $-0.685$, within $3\,\%$ of the prediction.

**Other baryons.** Solving the two equations gives $\mu_u = (4\mu_p+\mu_n)/5 = 1.852\,\mu_N$ and $\mu_d = (4\mu_n+\mu_p)/5 = -0.972\,\mu_N$. In the $\Lambda$ the $u$ and $d$ quarks form spin $0$, so its moment is that of the strange quark alone, $\mu_s = \mu_\Lambda = -0.613\,\mu_N$. The rest are predictions; for instance, for $\Sigma^+ = uus$,

$$
\mu_{\Sigma^+} = \tfrac43\mu_u - \tfrac13\mu_s = 2.469 + 0.204 = 2.67\,\mu_N ,
$$

against a measured $2.46\,\mu_N$.

![Magnetic moments of eight baryons in nuclear magnetons, quark-model values as open squares and measured values as dots. The proton, neutron and Lambda fix the three quark moments; the predicted values for the Sigma, Xi and Omega baryons have the right signs and lie within about 0.2 of the measurements](../../../figures/particle-physics/symmetries/baryon-magnetic-moments.svg)

The figure shows all five predictions. Every sign is right and the errors are about $0.2\,\mu_N$ or less. That is good for so simple a model and far outside the experimental errors, so the picture is approximate.

## Checks

- **Constituent masses.** From $\mu_q = Q_q\,(m_p/m_q)\,\mu_N$ the moments above give $m_u = 338$, $m_d = 322$ and $m_s = 510\unit{MeV}$ (masses in energy units). The first two add up, in threes, to roughly the nucleon mass, and the strange quark is heavier by about $180\unit{MeV}$, comparable with the $150\unit{MeV}$ steps of the decuplet.
- **Dimensions.** $e\hbar/m$ has units $\mathrm{C\,J\,s/kg} = \mathrm{J/T}$, a magnetic moment.
- **Equal moments.** If all $\mu_q$ were equal to $\mu$, the proton would have $\tfrac43\mu - \tfrac13\mu = \mu$, as three spins adding up to one half require.
- **Charges.** The only possible charges are $-1, 0, 1$ for $q\bar q$ and $-1, 0, 1, 2$ for $qqq$. No conventional meson has charge $2$.

## Limits and common mistakes

- **Taking the model for the full theory.** The strong interaction is described by quantum chromodynamics, in which a hadron also contains gluons and quark–antiquark pairs. The quark model keeps only the valence quarks, those that fix the quantum numbers. Binding is assumed, not derived.
- **Adding up the wrong masses.** The proton mass is not the sum of the few-$\mathrm{MeV}$ masses of its quarks. Only constituent masses add up approximately.
- **Treating the pion as an ordinary bound state.** Two constituent quarks of $330\unit{MeV}$ do not explain a mass of $138\unit{MeV}$. The pion is light because of *chiral symmetry*.
- **Thinking that quark content identifies a hadron.** $\pi^+$ and $\rho^+$ are both $u\bar d$, with $S = 0$ and $S = 1$; $p$ and $\Delta^+$ are both $uud$.
- **Assuming no other hadrons exist.** Color allows further neutral combinations: tetraquarks $qq\bar q\bar q$, pentaquarks $qqqq\bar q$, glueballs and hybrids with gluons. Candidates for tetraquarks and pentaquarks containing heavy quarks have been observed; their internal structure is still debated.

## Connections

The model gives physical content to the multiplets of [flavor SU(3)](flavor-su3.md) and to the [isospin](particle-isospin.md) rows inside them. *Hadron multiplets* lists the particles and their masses. *Color* turns the extra label introduced here into the charge of the strong interaction, *confinement* explains why quarks are not seen alone, and the *parton model* shows how fast quarks inside a proton are observed in collisions at high energy.
