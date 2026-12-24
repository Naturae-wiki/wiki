---
id: particle-physics/weak-interactions/cp-violation
title: CP violation
summary: Slight asymmetry between matter and antimatter in weak decays, arising from the CKM phase.
prerequisites: [particle-physics/weak-interactions/ckm-matrix, particle-physics/symmetries/charge-conjugation, particle-physics/symmetries/intrinsic-parity]
tags: [particle-physics, weak-interaction, cp-violation, unitarity-triangle, matter-antimatter-asymmetry]
aliases: [violazione di CP, violazione della simmetria CP]
references:
  - title: CP violation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/CP_violation
    license: CC-BY-SA-4.0
    note: Checked the 1964 discovery in kaons, the observation in charm in 2019, the need for three generations and the absence of a signal in the strong interaction.
  - title: "The Curious Early History of CKM Matrix -- miracles happen!"
    author: Stephen Lars Olsen
    url: https://arxiv.org/abs/2309.06042
    license: CC-BY-4.0
    note: Checked the 1964 experiment, the 2001 B-meson results, the definition of the triangle apex and the statement that the CKM phase is too weak for the cosmic asymmetry.
  - title: Observation of CP violation in two-body B-meson decays to charged pions and kaons
    author: LHCb Collaboration
    url: https://arxiv.org/abs/2012.05319
    license: CC-BY-4.0
    note: Source of the asymmetry -0.0824 in B0 to K+ pi- and of its sign convention.
  - title: Observation of charge-parity symmetry breaking in baryon decays
    author: LHCb Collaboration
    url: https://arxiv.org/abs/2503.16954
    license: CC-BY-4.0
    note: Source of the baryon asymmetry of 2.45 percent and its significance of 5.2 standard deviations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A $B^0$ meson can decay into $K^+\pi^-$. Its antiparticle, the $\bar B^0$, can decay into the mirror image with opposite charges, $K^-\pi^+$. If matter and antimatter obeyed the same laws up to a reflection in a mirror, the two decays would be equally frequent. They are not: the first happens about 18 % more often than the second. This is **CP violation**. It is rare and usually small, and within the Standard Model its observed forms trace back to one number, the phase in the [CKM matrix](ckm-matrix.md).

## The idea in words

The weak interaction breaks [parity](../symmetries/intrinsic-parity.md) $P$ and [charge conjugation](../symmetries/charge-conjugation.md) $C$ as strongly as it can. Their product survives this: $CP$ turns a left-handed neutrino into a right-handed antineutrino, and both exist. For some years $CP$ was thought to be the true mirror of nature. In 1964 James Christenson, James Cronin, Val Fitch and René Turlay found that a long-lived neutral kaon, which $CP$ symmetry forbids to decay into two pions, does so about twice in a thousand decays.

Where can such a difference hide? A particle and its antiparticle can differ in the *phase* of an amplitude. A phase alone is invisible, because rates depend on absolute squares. It becomes visible when two paths lead to the same final state and interfere, like light through two slits. CP violation is thus an interference effect, and it needs two paths with different phases of two different kinds.

## Precise statement

Let $A=A(i\to f)$ be the amplitude of a decay and $\bar A=A(\bar i\to\bar f)$ that of the CP-conjugate decay, in which every particle is replaced by its antiparticle and momenta are reversed. CP symmetry requires $|A|=|\bar A|$. The dimensionless **CP asymmetry**

$$
\mathcal A_{CP}=\frac{|\bar A|^2-|A|^2}{|\bar A|^2+|A|^2}
$$

must then vanish. A non-zero value is called **direct** CP violation, or violation in the decay. Two further types occur for neutral mesons that turn into their antiparticles: violation in the mixing, and violation in the interference between mixing and decay. They are described in *K and B mesons*.

## Why a complex coupling breaks CP

The term by which a $W$ joins an up-type quark $u_i$ and a down-type quark $d_j$, together with its Hermitian conjugate, is

$$
\frac g{\sqrt2}\left[V_{ij}\,\bar u_i\gamma^\mu P_Ld_j\,W_\mu^++V_{ij}^*\,\bar d_j\gamma^\mu P_Lu_i\,W^-_\mu\right].
$$

$CP$ exchanges particles and antiparticles, and so exchanges the two operators (at the reflected point of space). The numbers in front are not touched. After the operation $V_{ij}$ multiplies the second operator and $V_{ij}^*$ the first. The interaction is unchanged if $V_{ij}=V_{ij}^*$. A field can also be given an arbitrary phase, so the exact condition is that all phases of $V$ can be removed by such redefinitions. With three generations one phase resists, as counted on the page about the [CKM matrix](ckm-matrix.md).

## Two paths, two kinds of phase

Suppose that two mechanisms contribute, with amplitudes of size 1 and $r$. Their relative phase has two parts:

- the **weak phase** $\phi$ comes from the elements of $V$ and changes sign for the antiparticle;
- the **strong phase** $\delta$ comes from the strong interaction between the particles produced. That interaction respects $CP$, so $\delta$ is the same for both.

Then $A=1+r\,e^{\mathrm i(\delta+\phi)}$ and $\bar A=1+r\,e^{\mathrm i(\delta-\phi)}$. The squares are

$$
|A|^2=1+r^2+2r\cos(\delta+\phi),\qquad|\bar A|^2=1+r^2+2r\cos(\delta-\phi).
$$

Since $\cos(\delta-\phi)-\cos(\delta+\phi)=2\sin\delta\sin\phi$ and the sum of the two cosines is $2\cos\delta\cos\phi$,

$$
\mathcal A_{CP}=\frac{2r\sin\delta\sin\phi}{1+r^2+2r\cos\delta\cos\phi} .
$$

All three ingredients are necessary: a second amplitude ($r\ne0$), a weak phase and a strong phase. The left part of the figure shows the case $r=0.6$, $\delta=40°$, $\phi=50°$, which gives $|A|^2=1.36$, $|\bar A|^2=2.54$ and $\mathcal A_{CP}=0.30$.

![Left: two amplitudes of size 1 and 0.6 added as arrows, with the weak phase turning the second arrow one way for the decay (solid) and the other way for the antiparticle (dashed), so that the totals have different lengths. Right: the unitarity triangle with apex at 0.16 and 0.35 and sides 0.39, 0.91 and 1](../../../figures/particle-physics/weak-interactions/cp-interference-and-unitarity-triangle.svg)

## The size of the phase: the unitarity triangle

The columns of a unitary matrix are orthogonal. For the first and third columns,

$$
V_{ud}V_{ub}^*+V_{cd}V_{cb}^*+V_{td}V_{tb}^*=0 .
$$

Three complex numbers that add to zero form a closed triangle. If $V$ could be made real, the triangle would be flat. Its angles are

$$
\alpha=\arg\left(-\frac{V_{td}V_{tb}^*}{V_{ud}V_{ub}^*}\right),\quad
\beta=\arg\left(-\frac{V_{cd}V_{cb}^*}{V_{td}V_{tb}^*}\right),\quad
\gamma=\arg\left(-\frac{V_{ud}V_{ub}^*}{V_{cd}V_{cb}^*}\right).
$$

Changing the phase of a quark field rotates the whole triangle and leaves its shape alone. It is customary to divide by $V_{cd}V_{cb}^*$, so that one side runs from 0 to 1.

There are six such triangles, of very different shapes, but all have the same area $|J|/2$. The **Jarlskog invariant** is

$$
J=\mathrm{Im}\left(V_{us}V_{cb}V_{ub}^*V_{cs}^*\right)=s_{12}s_{23}s_{13}\,c_{12}c_{23}c_{13}^2\,\sin\delta_{13},
$$

where $s_{ij},c_{ij}$ are the sines and cosines of the mixing angles and $\delta_{13}$ is the CKM phase, written $\delta$ on the previous page. Every CP-violating difference of rates in the Standard Model of quarks contains $J$.

## Worked example 1: the triangle from four lengths

Lengths can reveal a phase, because a triangle is fixed by its sides. Take $|V_{us}|=0.22501$, $|V_{cb}|=0.04183$, $|V_{ub}|=0.003732$ and $|V_{td}|=0.00858$ from the global fit. Unitarity gives the rest: $|V_{ud}|=0.97435$, $|V_{cd}|=0.22487$, $|V_{tb}|=0.99912$. The sides divided by $|V_{cd}V_{cb}|=0.009406$ are

$$
R_u=\frac{0.97435\times0.003732}{0.009406}=0.387,\qquad R_t=\frac{0.00858\times0.99912}{0.009406}=0.911 .
$$

The cosine rule gives $\cos\gamma=(1+R_u^2-R_t^2)/2R_u=0.413$, so $\gamma=65.6°$. In the same way $\beta=22.7°$ and $\alpha=91.6°$. The apex lies at $(0.159,\,0.352)$. The triangle is not flat, so the magnitudes alone imply CP violation.

The area before rescaling is $\frac12(0.009406)^2\times0.352=1.56\times10^{-5}$, so $J=3.12\times10^{-5}$. The largest value possible for a unitary $3\times3$ matrix is $1/(6\sqrt3)=0.096$. CP violation is small because the mixing angles are small. The phase itself, about $66°$, is large.

The angle $\beta$ can also be measured directly, through $B^0\to J/\psi K^0_S$. LHCb found $\sin2\beta=0.717\pm0.015$, against $\sin(2\times22.7°)=0.713$ here. This is a consistency check rather than an independent prediction, since global fits use measurements of $\beta$ among their inputs.

## Worked example 2: B mesons into a kaon and a pion

LHCb measured $\mathcal A_{CP}=-0.0824\pm0.0047$ for $B^0\to K^+\pi^-$. The ratio of rates is $|A|^2/|\bar A|^2=1.0824/0.9176=1.18$, the 18 % of the introduction.

Two mechanisms compete. In a **penguin** amplitude the $\bar b$ antiquark becomes an $\bar s$ through a loop containing a $W$ and a top quark. In a **tree** amplitude $\bar b\to\bar u$ occurs directly, with the small factor $V_{ub}^*V_{us}$. Their relative weak phase is close to $\gamma$, apart from a minus sign that we include in $\delta$. Take a tree with $r=0.2$ of the penguin, a round number chosen for illustration. With $\phi=65.6°$ the formula reproduces the measured value for a strong phase $\delta\approx-16°$ (or for $-169°$, since one number does not fix the phase uniquely). The largest asymmetry that this $r$ allows is $0.35$.

The example shows the strength and the weakness of direct CP violation. It is easy to see, but hard to turn into a value of $\gamma$, because $r$ and $\delta$ depend on the strong interaction and are difficult to calculate.

## Checks

- **Limits.** For $r\to0$, $\phi\to0$ or $\delta\to0$ the asymmetry vanishes. Replacing $\phi$ by $-\phi$ exchanges particle and antiparticle and reverses its sign.
- **Two generations.** Setting $\theta_{13}=\theta_{23}=0$ gives $J=0$.
- **Dimensions.** $\mathcal A_{CP}$, $J$ and the sides of the triangle are pure numbers.

## Where it has been seen, and what is missing

After the kaons, CP violation was established in $B$ mesons in 2001 by the BaBar and Belle experiments, and in charmed mesons in 2019 by LHCb. In 2025 LHCb published the first observation in a baryon: an asymmetry of $(2.45\pm0.47)\,\%$ in $\Lambda_b^0\to pK^-\pi^+\pi^-$, which is 5.2 standard deviations from zero.

The universe contains matter and hardly any antimatter. Explaining this from a symmetric beginning requires CP violation, but the CKM phase is far too weak. Other sources are expected, and the lepton mixing matrix may contain one.

## Common mistakes

- **"Particle and antiparticle have different lifetimes."** The *CPT theorem* requires equal masses and equal total widths. CP violation shifts rates between channels, and the shifts add up to zero.
- **"The CKM phase is small."** The phase is large. The product of sines that multiplies it is small.
- **Ascribing the phase to $V_{ub}$ alone.** Its position depends on convention. The angles of the triangle and $J$ do not.
- **Expecting an asymmetry in every decay.** With one dominant amplitude the rates are nearly equal, whatever its phase.
- **Assuming that the strong interaction conserves CP for a known reason.** Its equations allow a CP-violating term, and experiments find none. This is the *strong CP problem*.

## Connections

The page combines the counting of phases for the [CKM matrix](ckm-matrix.md) with the discrete symmetries [C](../symmetries/charge-conjugation.md) and [P](../symmetries/intrinsic-parity.md). *K and B mesons* adds oscillations, in which the second path is the antiparticle itself. *Axions* are a proposed answer to the strong CP problem.
