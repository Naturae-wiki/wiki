---
id: particle-physics/beyond-the-standard-model/grand-unification
title: Grand unification
summary: Merging the three gauge couplings into a single group such as SU(5) at very high energy, predicting proton decay.
prerequisites: [particle-physics/standard-model/standard-model-gauge-group]
tags: [particle-physics, grand-unification, su5, proton-decay, running-couplings]
aliases: [grande unificazione, teorie di grande unificazione, GUT]
references:
  - title: Grand Unified Theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Grand_Unified_Theory
    license: CC-BY-SA-4.0
    note: Checked the 1974 proposals, the SU(5) and SO(10) multiplets, near and accurate coupling unification, the status of minimal SU(5), mass relations and monopoles (summarizing fetch).
  - title: Search for proton decay via p→e+η and p→μ+η with a 0.37 Mton-year exposure of Super-Kamiokande
    author: Super-Kamiokande Collaboration
    url: https://arxiv.org/abs/2409.19633
    license: CC-BY-4.0
    note: "Source of the 2024 limits: 1.4e34 years for a positron and an eta meson, 7.3e33 years for a muon and an eta, at 90 % confidence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Standard Model](../standard-model/standard-model-gauge-group.md) has three gauge groups, three unrelated coupling strengths, and five separate multiplets of matter in each generation. **Grand unification** is the hypothesis that all this is the remnant of one larger symmetry with a single coupling, visible only at energies of about $10^{15}$ to $10^{16}\unit{GeV}$. The idea explains several coincidences. It also makes a dramatic prediction: matter is not stable, because the proton should decay. After more than forty years of searching, no such decay has been seen. Grand unification therefore remains a hypothesis, and its simplest version is excluded.

## The idea in words

Color rotates three labels into one another, and weak isospin rotates two. Suppose that these are parts of a single list of five labels, and that nature allows all five to be mixed. Then a quark and a lepton are two states of the same object, as red and green are two states of one quark.

At low energy we do not see this, because the larger symmetry is assumed to be hidden in the same way as the electroweak one, by a Higgs field with a constant value, but at an enormously higher scale $M_X$. The rotations that mix quark labels with lepton labels have their own gauge bosons, with masses near $M_X$. Exchanging one of them turns quarks into leptons. This is extremely rare since $M_X$ is so large, just as weak decays are slow because the $W$ is heavy.

A single symmetry has a single coupling. The three couplings we measure are different, but couplings change with energy. The hypothesis requires that they meet.

## Precise statement: SU(5)

In 1974 Howard Georgi and Sheldon Glashow proposed [SU(5)](../../algebra/lie-groups-and-lie-algebras/sun-groups.md), the group of $5\times5$ unitary matrices with determinant 1. Let the first three labels be colors and the last two weak isospin. $\mathrm{SU}(5)$ has $5^2-1=24$ generators: 8 of color, 3 of weak isospin, 1 proportional to hypercharge, and 12 new ones. The new gauge bosons, called $X$ and $Y$, carry color and electric charges $\pm\frac43$ and $\pm\frac13$.

It is convenient to list only left-chiral fields, replacing $d_R$ by the left-chiral field $d^c$ of its antiparticle, and so on. The fifteen fields of one generation then fill two multiplets exactly:

$$
\bar{\mathbf5}=(d^c_r,d^c_g,d^c_b,\,e,\,-\nu),\qquad \mathbf{10}=(u^c,\ Q_L,\ e^c),
$$

with $3+2=5$ and $3+6+1=10$ members. The $\mathbf{10}$ is the antisymmetric product of two $\mathbf5$.

**Charge is quantized.** The electric charge is now one of the generators, so its sum over any multiplet is zero. For the $\bar{\mathbf5}$: $3Q(d^c)+Q(e)+Q(\nu)=0$, hence $Q(d^c)=\frac13$ and

$$
Q(d)=\tfrac13Q(e)=-\tfrac13 .
$$

Quarks have thirds of the electron charge *because* there are three colors. The $\mathbf{10}$ follows by adding charges pairwise. The $\mathbf5$ has charges $-\frac13$ (three times), $1$ and $0$, so the pairs give $-\frac23$ (three times, $u^c$), $\frac23$ (three times, $u$), $-\frac13$ (three times, $d$) and $1$ ($e^c$). All agree with observation.

**The mixing angle at $M_X$.** All generators must have the same normalization, for example the same sum of squares over the $\mathbf5$. For $T_3$ this is $2\cdot\frac14=\frac12$. For $Y=(-\frac13,-\frac13,-\frac13,\frac12,\frac12)$ it is $\frac56$. The properly normalized generator is $\sqrt{3/5}\,Y$, so $g'Y=g_1\sqrt{3/5}\,Y$ with $g_1=\sqrt{5/3}\,g'$. At unification $g_1=g$, and

$$
\sin^2\theta_W=\frac{g'^2}{g^2+g'^2}=\frac{3/5}{1+3/5}=\frac38 .
$$

The measured value near the $Z$ mass is $0.231$. This is not a contradiction, because the prediction holds at $M_X$.

## Running the couplings down

Define $\alpha_i=g_i^2/4\pi$ for $i=1,2,3$, with $g_2=g$ and $g_3=g_s$. Quantum corrections make them depend on the energy scale $\mu$. That they do is established by experiment. At lowest order

$$
\frac{\dd\alpha_i^{-1}}{\dd\ln\mu}=-\frac{b_i}{2\pi},\qquad
b_i=-\frac{11}3C_i+\frac23\sum_\text{fermions}T_i+\frac13\sum_\text{scalars}T_i ,
$$

a result of quantum field theory that we quote. Here $C_i=N$ for $\mathrm{SU}(N)$ and $0$ for $\mathrm U(1)$. The sums run over left-chiral fermion and complex scalar multiplets, with $T=\frac12$ for each triplet or doublet, and $\frac35Y^2$ for each field in the case $i=1$.

For color, a generation contains four triplets or antitriplets, so $b_3=-11+\frac23\cdot3\cdot2=-7$. For weak isospin there are four doublets per generation, counting colors, and one Higgs doublet: $b_2=-\frac{22}3+4+\frac16=-\frac{19}6$. For hypercharge $\sum Y^2=\frac{10}3$ per generation, so $b_1=\frac23\cdot3\cdot\frac35\cdot\frac{10}3+\frac13\cdot\frac35\cdot\frac12=\frac{41}{10}$.

Integrating from $M_Z$ to the point $M_X$ where all three equal $\alpha_G$,

$$
\alpha_i^{-1}(M_Z)=\alpha_G^{-1}+\frac{b_i}{2\pi}\ln\frac{M_X}{M_Z}.
$$

Two unknowns and three equations leave one test, free of $\alpha_G$ and $M_X$:

$$
\frac{\alpha_2^{-1}-\alpha_3^{-1}}{\alpha_1^{-1}-\alpha_2^{-1}}=\frac{b_2-b_3}{b_1-b_2}.
$$

## Worked example 1: do they meet?

At $M_Z=91.19\unit{GeV}$ take $\alpha^{-1}=127.9$, $\sin^2\theta_W=0.2312$ and $\alpha_s=0.118$. Then

$$
\alpha_1^{-1}=\tfrac35(1-\sin^2\theta_W)\,\alpha^{-1}=59.0,\qquad\alpha_2^{-1}=\sin^2\theta_W\,\alpha^{-1}=29.6,\qquad\alpha_3^{-1}=8.5 .
$$

The left side of the test is $0.717$. The Standard Model gives $\frac{115}{218}=0.528$. The lines miss: they cross in pairs at $1.0\times10^{13}$, $2.4\times10^{14}$ and $9.5\times10^{16}\unit{GeV}$.

If every known particle has a partner as in *supersymmetry*, which also requires a second Higgs doublet, the coefficients become $\frac{33}5$, $1$ and $-3$, and the right side is $\frac57=0.714$. With all partners at $1\unit{TeV}$ the three crossings lie between $1.0$ and $2.5\times10^{16}\unit{GeV}$, with $\alpha_G\approx\frac1{26}$.

![Inverse gauge couplings against energy scale from 100 GeV to 10¹⁸ GeV, with the hypercharge line solid, the weak line dashed and the strong line dotted. Left: with Standard Model particles the three lines cross in pairs at three different points. Right: with superpartners at 1 TeV they nearly meet at one point near 10¹⁶ GeV](../../../figures/particle-physics/beyond-the-standard-model/running-gauge-couplings.svg)

This agreement is suggestive, not proof. It assumes that nothing else appears over thirteen powers of ten in energy, and the partners have not been observed. Other new particles can also make the lines meet.

## Worked example 2: how long does a proton live?

An $X$ boson can turn two $u$ quarks into a positron and an anti-$d$ quark. Together with the spectator $d$ this gives

$$
p\to e^++\pi^0 .
$$

Baryon number and lepton number both fall by one, so $B-L$ is conserved. As in *Fermi theory*, exchange of a heavy boson gives an amplitude proportional to $\alpha_G/M_X^2$. The rate is its square times a factor of dimension (energy)$^5$, for which the natural choice is the proton mass:

$$
\tau_p\sim\frac{\hbar}{\alpha_G^2}\,\frac{M_X^4}{m_p^5}\qquad(c=1).
$$

This estimate can be wrong by a factor of ten or more, since it ignores the internal structure of the proton. With $\alpha_G=\frac1{42}$, about the value near the first crossings above, it gives $5\times10^{27}$ years for $M_X=10^{14}\unit{GeV}$ and $5\times10^{31}$ years for $10^{15}\unit{GeV}$. For the supersymmetric values, $2\times10^{16}\unit{GeV}$ and $\frac1{26}$, it gives $3\times10^{36}$ years.

**Watching many protons.** Nobody waits $10^{34}$ years. The Super-Kamiokande detector in Japan watches a large tank of water. One kiloton contains $3.34\times10^{32}$ protons. Data equivalent to $450$ kiloton-years are thus $1.5\times10^{35}$ proton-years. If the lifetime were $10^{34}$ years, $15$ protons would have decayed to $e^+\pi^0$, and with a detection efficiency of about $38\,\%$ nearly six would have been found. None was. With zero events observed, the $90\,\%$ limit corresponds to $2.3$ expected events:

$$
\frac{\tau}{\mathcal B}>\frac{1.5\times10^{35}\times0.385}{2.3}=2.5\times10^{34}\ \text{years},
$$

where $\mathcal B$ is the fraction of decays into this channel. The published analysis obtained $2.4\times10^{34}$ years.

## What experiments say

All limits are at $90\,\%$ confidence, from Super-Kamiokande.

| decay | limit on $\tau/\mathcal B$ (years) | paper |
|---|---|---|
| $p\to e^+\pi^0$ | $2.4\times10^{34}$ | 2020 |
| $p\to\mu^+\pi^0$ | $1.6\times10^{34}$ | 2020 |
| $p\to e^+\eta$ | $1.4\times10^{34}$ | 2024 |
| $p\to\bar\nu K^+$ | $5.9\times10^{33}$ | 2014 |

By the estimate above, the first line requires $M_X\gtrsim5\times10^{15}\unit{GeV}$ for $\alpha_G=\frac1{42}$. The minimal $\mathrm{SU}(5)$ model fails twice: its couplings do not meet, and its proton would decay too fast. The channel $\bar\nu K^+$ is important for supersymmetric models, in which additional heavy particles can produce it.

**Established:** the three couplings run, and the fermions fit the multiplets without gaps. **Hypothesis:** that a unified group exists, that the couplings are exactly equal somewhere, and that the proton decays.

## Checks

- **Dimensions.** $M_X^4/m_p^5$ is an inverse energy, and multiplying by $\hbar$ gives a time.
- **Limit $M_X\to\infty$.** The proton becomes stable, as in the Standard Model at any observable level.
- **Anomalies.** The sum of $Y$ over the fifteen left-chiral fields vanishes separately in each multiplet, for example $3\cdot\frac13+2\cdot(-\frac12)=0$.

## Common mistakes and limits

- **"The electroweak theory is a grand unified theory."** It has two independent couplings.
- **"Unification has been observed because the lines meet."** The meeting is an extrapolation, and it fails with the known particles alone.
- **Forgetting the factor $\frac53$.** The meeting of couplings can be tested only after the normalization of hypercharge is fixed by the group.
- **"A limit of $10^{34}$ years means the proton lives that long."** It is a lower limit, for one decay channel at a time.
- **Taking SU(5) for the whole subject.** In $\mathrm{SO}(10)$ one multiplet of 16 holds a full generation and a right-chiral neutrino. Such models can evade the limits.
- **Ignoring other predictions.** Simple models relate the masses of charged leptons and down-type quarks, and most of these relations fail unless the model is extended. Many models also predict *magnetic monopoles*, which have not been found.

## Connections

The page builds on the multiplets and hypercharges of the [Standard Model gauge group](../standard-model/standard-model-gauge-group.md) and on the matrices of [SU(N)](../../algebra/lie-groups-and-lie-algebras/sun-groups.md). *Beta functions* derives the running, *supersymmetry phenomenology* discusses the partners that improve the meeting, and the *hierarchy problem* asks why the electroweak scale stays so far below $M_X$.
