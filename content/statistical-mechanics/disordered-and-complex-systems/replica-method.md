---
id: statistical-mechanics/disordered-and-complex-systems/replica-method
title: Replica method
summary: A technique for averaging over disorder using many copies of the system, with replica symmetry breaking.
prerequisites: [statistical-mechanics/disordered-and-complex-systems/spin-glasses]
tags: [statistical-mechanics, replica-method, disorder, spin-glasses, replica-symmetry-breaking]
aliases: [metodo delle repliche, trucco delle repliche]
references:
  - title: Replica trick
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Replica_trick
    license: CC-BY-SA-4.0
    note: Checked the identities, the open mathematical status of the continuation in n, the random energy model at one step of replica symmetry breaking and the uses outside physics.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a [spin glass](spin-glasses.md) the couplings are random but frozen. The free energy of one particular set of couplings is of little interest and would take a separate calculation for each sample. What is wanted is the average over all sets, and this requires averaging the logarithm of a partition function, which is hard. The replica method trades this for the average of a power of the partition function, which is much easier, at the price of a limit that is mathematically delicate.

## The idea in words

A physical quantity of a large disordered sample should be nearly the same for every sample prepared in the same way. This property is called **self-averaging**. It holds for the free energy per spin, because, loosely speaking, distant parts of a large sample act as independent samples. The average over disorder is then also the typical value.

The partition function $Z$ itself is not self-averaging. It is exponential in the size, so rare samples with exceptionally large $Z$ can dominate its mean although one never meets them.

The trick is to consider $n$ identical copies of the system, the **replicas**, all with the same couplings. Their joint partition function is $Z^n$. Averaging over the couplings is now simple, and it leaves $n$ copies without disorder that interact with each other: they have all felt the same couplings, so they tend to look alike. The similarity of two replicas becomes the order parameter. At the end $n$ is sent to zero.

## Precise statement

Let a bar denote the average over disorder, and $\beta=1/k_\text{B}T$. The **quenched** free energy per spin, in joules, is

$$
f=-\frac{1}{\beta N}\,\overline{\ln Z}
$$

The **annealed** one is $f_\text{a}=-\frac{1}{\beta N}\ln\overline Z$. The logarithm is concave, so $\overline{\ln Z}\le\ln\overline Z$ and $f\ge f_\text{a}$. The two may or may not coincide.

For small $n$, $Z^n=e^{n\ln Z}=1+n\ln Z+O(n^2)$. Averaging and taking the logarithm gives the **replica identity**

$$
\overline{\ln Z}=\lim_{n\to0}\frac1n\ln\overline{Z^n}
$$

which holds for real $n$. The method consists of computing $\overline{Z^n}$ for positive integers $n$ and continuing the resulting formula to $n\to0$. The continuation is an assumption: a function is not fixed by its values at the integers without further conditions. In addition, one takes $N\to\infty$ before $n\to0$, the opposite of the correct order.

**A test case.** Let $Z=e^{\mu+\sigma x}$ with $x$ a standard [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) variable. Then $\overline{Z^n}=e^{n\mu+n^2\sigma^2/2}$, and $\frac1n\ln\overline{Z^n}=\mu+n\sigma^2/2$. At $n\to0$ this is $\mu$, the correct $\overline{\ln Z}$. At $n=1$ it is the annealed value $\mu+\sigma^2/2$, raised by the rare large values of $Z$.

## Application to the Sherrington–Kirkpatrick model

The energy is $E=-\sum_{i<j}J_{ij}s_is_j$, with independent Gaussian couplings of mean zero and variance $J^2/N$. Label the replicas by $a=1,\dots,n$.

**Step 1: average.** For a Gaussian variable $J_{ij}$, $\overline{e^{J_{ij}A}}=e^{J^2A^2/2N}$. Here $A=\beta\sum_as_i^as_j^a$, so

$$
\overline{Z^n}=\sum_{\{s\}}\exp\left[\frac{\beta^2J^2}{2N}\sum_{i<j}\Big(\sum_as_i^as_j^a\Big)^2\right]
$$

**Step 2: bring out the overlaps.** Expand the square as $n+2\sum_{a<b}s_i^as_i^bs_j^as_j^b$ and sum over pairs of sites. Neglecting terms that do not grow with $N$, the exponent becomes

$$
\frac{N\beta^2J^2n}{4}+\frac{\beta^2J^2}{2N}\sum_{a<b}\Big(\sum_is_i^as_i^b\Big)^2
$$

Sites are coupled only through $\frac1N\sum_is_i^as_i^b$, the **overlap** of replicas $a$ and $b$: it is $1$ if they are identical and $0$ if they are unrelated.

**Step 3: separate the sites.** The square of a sum $X$ is removed by the Gaussian integral

$$
e^{cX^2/2N}\propto\int\dd q\,e^{-Ncq^2/2+cqX},\qquad c=\beta^2J^2
$$

used once for each pair $a<b$. The sites become independent, and with the [saddle-point method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) for large $N$

$$
\frac1N\ln\overline{Z^n}=\frac{n\beta^2J^2}{4}-\frac{\beta^2J^2}{2}\sum_{a<b}q_{ab}^2+\ln\sum_{s^1\dots s^n}\exp\Big(\beta^2J^2\sum_{a<b}q_{ab}s^as^b\Big)
$$

evaluated where it is stationary in all $q_{ab}$. The stationary value of $q_{ab}$ is the mean overlap of the two replicas.

**Step 4: assume symmetry.** The replicas are identical copies, so the natural guess is $q_{ab}=q$ for all pairs. This is the **replica-symmetric** solution. There are $n(n-1)/2$ pairs, and $2\sum_{a<b}s^as^b=(\sum_as^a)^2-n$. One more Gaussian integral, over $z$ with weight $\mathrm Dz=e^{-z^2/2}\,\dd z/\sqrt{2\pi}$, makes the replicas independent. The sum over spins is

$$
e^{-n\beta^2J^2q/2}\int\mathrm Dz\,\big[2\cosh(\beta J\sqrt q\,z)\big]^n
$$

**Step 5: let $n\to0$.** With $\int\mathrm Dz\,g^n\simeq1+n\int\mathrm Dz\ln g$ every term is proportional to $n$. Dividing by $n$,

$$
-\beta f=\frac{\beta^2J^2}{4}(1-q)^2+\int\mathrm Dz\,\ln\big[2\cosh(\beta J\sqrt q\,z)\big]
$$

Setting the derivative with respect to $q$ to zero, and integrating by parts over $z$, gives

$$
q=\int\mathrm Dz\,\tanh^2(\beta J\sqrt q\,z)
$$

For small $q$ the right-hand side is about $\beta^2J^2q$, so a solution $q>0$ appears below $T_\text{c}=J/k_\text{B}$. This agrees with the divergence of the spin-glass susceptibility.

## The failure of symmetry

At low temperature this solution cannot be right. The equation for $q$ gives $q\simeq1-\sqrt{2/\pi}\,k_\text{B}T/J$, and the entropy per spin tends to $-k_\text{B}/2\pi=-0.159\,k_\text{B}$. The entropy of discrete spins is the logarithm of a number of states and can never be negative. Numerically it changes sign at $0.27\,J/k_\text{B}$, as the figure shows.

![Left: replica-symmetric solution of the Sherrington-Kirkpatrick model; the order parameter (dashed) vanishes at the critical temperature and the entropy per spin (solid) becomes negative below 0.27 J/k. Right: random energy model; the quenched free energy (solid) is constant below the critical temperature and the annealed one (dashed) falls below it, while averages over samples of 20 spins (squares) follow the quenched one with a finite-size shift](../../../figures/statistical-mechanics/disordered-and-complex-systems/replica-sk-and-random-energy.svg)

Jairo de Almeida and David Thouless located the cause in 1978: the symmetric point is not a stable saddle. Without field, stability requires $\beta^2J^2\int\mathrm Dz\,\cosh^{-4}(\beta J\sqrt q\,z)<1$. At $T=0.5\,J/k_\text{B}$ the left-hand side is $1.36$, and it exceeds $1$ at every temperature below $T_\text{c}$.

The physical reason is the existence of many valleys. Two replicas in the same valley have a large overlap, two in different valleys a smaller one, so not all pairs are equivalent. This is **replica symmetry breaking**. Giorgio Parisi found in 1979 how to parametrize it: divide the replicas into groups, the groups into subgroups, and so on without end. The number $q$ is replaced by a function, which describes the probability distribution of the overlap of two copies of the same sample. The ground-state energy per spin changes from $-0.798J$ to $-0.763J$, and the entropy vanishes at $T=0$. Francesco Guerra and Michel Talagrand later proved that Parisi's free energy is exact.

## Worked example: one step of breaking in the random energy model

The simplest case that can be followed completely has $2^N$ levels $E_j$ that are independent Gaussian numbers of variance $NJ^2/2$, as large as the energy of one configuration in the model above. A replica chooses a level, so

$$
\overline{Z^n}=\sum_{j_1\dots j_n}\overline{e^{-\beta(E_{j_1}+\dots+E_{j_n})}}
$$

Suppose the replicas divide into $n/m$ groups of $m$, each group sharing one level. The groups choose their levels in about $2^{Nn/m}$ ways, and each contributes $\overline{e^{-m\beta E}}=e^{Nm^2\beta^2J^2/4}$. Hence

$$
\frac{1}{nN}\ln\overline{Z^n}=\frac{\ln2}{m}+\frac{m\beta^2J^2}{4}
$$

If all replicas are separate, $m=1$, and we find the annealed result $-\beta f=\ln2+\beta^2J^2/4$. Its entropy, $k_\text{B}(\ln2-\beta^2J^2/4)$, is negative below

$$
T_\text{c}=\frac{J}{2k_\text{B}\sqrt{\ln2}}=0.601\,\frac{J}{k_\text{B}}
$$

Below $T_\text{c}$ we make the expression stationary in $m$. The derivative vanishes at $m=2\sqrt{\ln2}/\beta J=T/T_\text{c}$, which lies between $0$ and $1$ as the limit $n\to0$ requires. Substituting,

$$
f=-J\sqrt{\ln2}=-0.833J
$$

independent of temperature. The system is frozen into its few lowest levels. A direct argument confirms it: the expected number of levels at energy $E$ is about $2^Ne^{-E^2/NJ^2}$, which falls below one at $|E|=NJ\sqrt{\ln2}$.

In the limit $n\to0$, $m$ becomes a probability: two copies of the same sample occupy different levels with probability $m$ and the same one with probability $1-T/T_\text{c}$. In the random samples behind the figure, with $N=20$, the second is $0.48$ at $T=0.3\,J/k_\text{B}$, against a prediction of $0.50$. Their free energy there is $-0.775J$. The difference from $-0.833J$ is a finite-size effect that shrinks slowly, as $(\ln N)/N$.

## Checks

**Dimensions.** $\beta J$, $q$ and $m$ are pure numbers, so $f$ has the units of $1/\beta$, joules.

**High temperature.** With $q=0$ the first model gives $f=-k_\text{B}T\ln2-J^2/4k_\text{B}T$. For $J\to0$ this is the free energy of independent spins.

**Bound.** In both models $f\ge f_\text{a}$ at all temperatures, with equality above $T_\text{c}$.

## Common mistakes

- **Replacing $\overline{\ln Z}$ by $\ln\overline Z$.** In the random energy model this gives $-1.39J$ instead of $-0.833J$ at $T=0.2\,J/k_\text{B}$.
- **Expecting a minimum in $q$.** For $n<1$ the number of pairs $n(n-1)/2$ is negative, and the correct saddle maximizes $f$ with respect to $q$.
- **Taking replicas as parts of the sample.** They are a calculational device, although two copies with the same couplings can be simulated to measure overlaps.
- **Calling the method a proof.** The exchange of limits and the continuation in $n$ are not justified in general. Results are trusted because they agree with independent methods where these exist.

## Connections

The method answers the question left open by the page on [spin glasses](spin-glasses.md), and the overlap extends the Edwards–Anderson parameter defined there. It is also used for structural glasses, polymers in random media, neural networks, error-correcting codes and compressed sensing. The main alternative is the *cavity method*, which adds one spin to a system of $N$ and reaches the same results without the limit $n\to0$.
