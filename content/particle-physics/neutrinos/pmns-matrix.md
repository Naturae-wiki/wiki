---
id: particle-physics/neutrinos/pmns-matrix
title: PMNS matrix
summary: Unitary mixing matrix of lepton flavors, with three angles and phases, analogous to CKM.
prerequisites: [particle-physics/neutrinos/neutrino-oscillations, particle-physics/weak-interactions/ckm-matrix]
tags: [particle-physics, neutrinos, lepton-mixing, cp-violation, unitarity]
aliases: [matrice PMNS, matrice di Pontecorvo-Maki-Nakagawa-Sakata, matrice di mescolamento dei leptoni]
references:
  - title: "NuFit 7.0: global analysis of three-flavor neutrino oscillations"
    author: Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro, Thomas Schwetz
    url: https://arxiv.org/abs/2612.27390
    license: CC-BY-4.0
    note: "Source of all angles, phase, mass differences, the maximal Jarlskog invariant, its quark counterpart and the parametrization with Majorana phases (December 2026)."
  - title: "Neutrino Physics"
    author: P. Hernandez
    url: https://arxiv.org/abs/1708.01046
    license: CC-BY-4.0
    note: "Checked the origin of the matrix, the counting of angles and phases for Dirac and Majorana neutrinos, and the names behind PMNS."
  - title: "Global fit analysis of neutrino oscillations in the JUNO era"
    author: M. Beccaria, D. V. Forero, P. Martínez-Miravé, C. A. Ternes, M. Tórtola, J. W. F. Valle
    url: https://arxiv.org/abs/2612.18488
    license: CC-BY-4.0
    note: "Second global fit (December 2026), used to compare the phase, the octant of the 2-3 angle and the preference for normal ordering."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quarks mix, and so do leptons. The three neutrinos that the $W$ boson pairs with the electron, the muon and the tau are not the three neutrinos of definite mass. The table that connects the two sets is the **PMNS matrix**, named after Bruno Pontecorvo, Ziro Maki, Masami Nakagawa and Shoichi Sakata. It plays the same part as the [CKM matrix](../weak-interactions/ckm-matrix.md) for quarks, and it is counted and parametrized in the same way. Its numbers look completely different. The quark matrix is close to the identity, while in the lepton matrix no entry except one is small.

## The idea in words

For quarks we name the particles by their mass, and say that a $W$ turns an up quark into a mixture of $d$, $s$ and $b$. For neutrinos the habit is the opposite. We never see a neutrino directly; we see the charged lepton it makes. So the names $\nu_e,\nu_\mu,\nu_\tau$ refer to the partners of $e$, $\mu$, $\tau$, and the states of definite mass have only numbers, $\nu_1,\nu_2,\nu_3$.

Each row of the matrix is the recipe for one flavour in terms of mass states. Each column, read downwards, gives the flavours contained in one mass state. The right part of the figure shows the columns as bars. $\nu_1$ is mostly electron flavour, $\nu_2$ contains all three in comparable amounts, and $\nu_3$ is almost entirely muon and tau flavour in similar parts.

## Precise statement

Let $\ell_\alpha=(e,\mu,\tau)$ and $\nu_i$ be fields of definite mass. The coupling of the $W$ to leptons is

$$
\frac g{\sqrt2}\,U_{\alpha i}\;\bar\ell_\alpha\,\gamma^\mu P_L\,\nu_i,\qquad
\nu_\alpha=\sum_iU_{\alpha i}\nu_i,\qquad U^\dagger U=1,
$$

with $g$ and $P_L$ as in [W and Z bosons](../weak-interactions/w-and-z-bosons.md). The entries are dimensionless complex numbers. The *state* created by the field $\bar\nu_\alpha$ contains the conjugate, $|\nu_\alpha\rangle=\sum_iU^*_{\alpha i}|\nu_i\rangle$, as used for [neutrino oscillations](neutrino-oscillations.md). The number $|U_{\alpha i}|^2$ is both the probability of finding mass $m_i$ in $\nu_\alpha$ and that of finding flavour $\alpha$ in $\nu_i$.

Note one difference of layout. In $V_{ij}$ the first index belongs to the upper member of the pair, the $u$-type quark. In $U_{\alpha i}$ it belongs to the lower one, the charged lepton.

## Where it comes from, and how many parameters it has

As for quarks, the mass terms are matrices in generation space, and nothing forces them to be diagonal in the same basis. Rotating the left-chiral charged leptons with $U_\ell$ and the neutrinos with $U_\nu$ gives $U=U_\ell^\dagger U_\nu$, a unitary matrix.

A unitary $n\times n$ matrix has $n^2$ real parameters, of which $n(n-1)/2$ are angles and $n(n+1)/2$ are phases. How many phases can be removed depends on what a neutrino is.

**Dirac neutrinos.** If neutrinos differ from antineutrinos, the phase of each of the $2n$ fields is free. As in the CKM case, $2n-1$ phases disappear and $(n-1)(n-2)/2$ remain: for $n=3$, one.

**Majorana neutrinos.** If a neutrino is its own antiparticle, its mass term is not invariant under a change of phase, as the page *Dirac and Majorana masses* shows. Only the $n$ charged-lepton phases can be used. There remain

$$
\frac{n(n+1)}2-n=\frac{n(n-1)}2 ,
$$

which is three for $n=3$. The two extra ones are called **Majorana phases**. They exist even for $n=2$, where a Dirac matrix has none.

The standard parametrization covers both cases:

$$
U=\begin{pmatrix}1&0&0\\0&c_{23}&s_{23}\\0&-s_{23}&c_{23}\end{pmatrix}
\begin{pmatrix}c_{13}&0&s_{13}e^{-\mathrm i\delta}\\0&1&0\\-s_{13}e^{\mathrm i\delta}&0&c_{13}\end{pmatrix}
\begin{pmatrix}c_{12}&s_{12}&0\\-s_{12}&c_{12}&0\\0&0&1\end{pmatrix}
\begin{pmatrix}e^{\mathrm i\alpha_1}&0&0\\0&e^{\mathrm i\alpha_2}&0\\0&0&1\end{pmatrix},
$$

with $s_{ij}=\sin\theta_{ij}$ and $c_{ij}=\cos\theta_{ij}$. The last factor is dropped for Dirac neutrinos.

## The measured values

The global fit NuFIT 7.0, with data up to December 2026, gives for normal ordering ($\nu_3$ heaviest):

| | best fit, $1\sigma$ | $3\sigma$ range | CKM angle |
|---|---|---|---|
| $\theta_{12}$ | $33.46^{+0.34}_{-0.35}$° | $32.4$° to $34.5$° | $13.0$° |
| $\theta_{23}$ | $43.9^{+4.4}_{-0.9}$° | $41.6$° to $49.7$° | $2.40$° |
| $\theta_{13}$ | $8.61^{+0.10}_{-0.11}$° | $8.27$° to $8.91$° | $0.214$° |
| $\delta$ | $207^{+24}_{-38}$° | $117$° to $406$° | about $66$° |

These numbers belong to the variant of the fit that includes IceCube as its only atmospheric data. The range of $\delta$ contains $180°$ and $360°$, where $\sin\delta=0$. The Majorana phases are unknown.

![Left: magnitudes of the PMNS matrix elements as squares of proportional area; only the electron element of the third state, 0.15, is small. Right: the flavour content of the mass states as divided bars, in normal ordering with the third state on top and in inverted ordering with the third state at the bottom](../../../figures/particle-physics/neutrinos/pmns-matrix-and-mass-states.svg)

## Worked example 1: from angles to the matrix

From $\sin^2\theta_{12}=0.3039$, $\sin^2\theta_{13}=0.0224$ and $\sin^2\theta_{23}=0.480$, the first row is

$$
|U_{e1}|=\sqrt{0.6961\times0.9776}=0.825,\quad|U_{e2}|=\sqrt{0.3039\times0.9776}=0.545,\quad|U_{e3}|=0.150 .
$$

The squares are $0.681$, $0.297$ and $0.022$, with sum 1. Multiplying the matrices with $\delta=207°$ gives all nine magnitudes:

$$
|U|=\begin{pmatrix}0.825&0.545&0.150\\0.323&0.653&0.685\\0.464&0.526&0.713\end{pmatrix}.
$$

The rows are $e,\mu,\tau$. The two lower rows depend on $\delta$ and $\theta_{23}$ and are much less certain than the first. At $3\sigma$, $|U_{\mu1}|$ can lie anywhere from $0.26$ to $0.50$.

## CP violation in oscillations

For antineutrinos $U$ is replaced by $U^*$. Do they oscillate differently? Square the general amplitude and write $\Delta_{ij}=\Delta m^2_{ij}L/4E$. The part that changes sign under $U\to U^*$ is

$$
P(\nu_\mu\to\nu_e)-P(\bar\nu_\mu\to\bar\nu_e)=4\sum_{i>j}\mathrm{Im}\left(U^*_{\mu i}U_{ei}U_{\mu j}U^*_{ej}\right)\sin2\Delta_{ij}.
$$

Unitarity makes the three imaginary parts equal in size. With

$$
J=\mathrm{Im}\left(U_{e1}U_{\mu2}U^*_{e2}U^*_{\mu1}\right)=s_{12}c_{12}\,s_{23}c_{23}\,s_{13}c_{13}^2\,\sin\delta ,
$$

they are $-J$, $+J$ and $-J$ for the pairs $21$, $31$ and $32$. Since $\Delta_{31}=\Delta_{21}+\Delta_{32}$, we can use the identity $\sin2a+\sin2b-\sin2(a+b)=4\sin a\sin b\sin(a+b)$ and find

$$
P(\nu_\mu\to\nu_e)-P(\bar\nu_\mu\to\bar\nu_e)=-16\,J\,\sin\Delta_{21}\sin\Delta_{31}\sin\Delta_{32}.
$$

$J$ is the **Jarlskog invariant**. It does not change when fields are given new phases. The formula says that a CP difference needs all three angles, $\sin\delta\ne0$ and three different masses.

## Worked example 2: how large can the effect be?

The factor in front of $\sin\delta$ is $0.0336$. For quarks the invariant is $3.12\times10^{-5}$, so leptons could violate CP about a thousand times more strongly by this measure. For $\delta=207°$, $J=-0.0153$.

Take a beam of $0.6\unit{GeV}$ over $295\unit{km}$. Then $\sin\Delta_{21}=0.0464$, while the other two sines are nearly 1. The difference is $16\times0.0153\times0.0463=0.0113$. The probabilities themselves are $0.048$ for neutrinos and $0.037$ for antineutrinos, an asymmetry of $13\,\%$. For $\delta=270°$ it would be $29\,\%$. These are vacuum values. Matter in the Earth contains electrons and no positrons, so it also produces a difference, which experiments must subtract.

## Checks

- **Majorana phases.** Replacing $U_{\alpha i}$ by $U_{\alpha i}e^{\mathrm i\alpha_i}$ leaves every product $U^*_{\alpha i}U_{\beta i}$ unchanged. Oscillations cannot reveal these phases, nor whether neutrinos are Majorana particles.
- **Two generations.** For $\theta_{13}=\theta_{23}=0$, $U$ is a rotation, $J=0$ and the two-flavour oscillation formula returns.
- **Survival.** For $\alpha=\beta$ the product is $|U_{\alpha i}|^2|U_{\alpha j}|^2$, which is real. Disappearance in vacuum is therefore the same for neutrinos and antineutrinos, as CPT symmetry requires.

## Common mistakes

- **Reading $\nu_1,\nu_2,\nu_3$ as light, medium and heavy.** The numbers follow electron content: $\nu_1$ has the most, $\nu_3$ the least. In inverted ordering $\nu_3$ is the lightest.
- **Saying that $\nu_1$ "is" the electron neutrino.** It would interact as $\nu_\mu$ or $\nu_\tau$ in about 32 cases out of 100.
- **Treating $\delta$ as measured.** The second global fit of December 2026 finds a best value of $1.08\pi=194°$ in normal ordering. Both fits allow CP conservation there.
- **Assuming unitarity was tested as for quarks.** The matrix printed above is unitary by construction. Extra neutrinos without weak interactions would make the $3\times3$ block slightly non-unitary.
- **Expecting an explanation.** The Standard Model does not say why lepton mixing is large and quark mixing small.

## Connections

This page combines the algebra of the [CKM matrix](../weak-interactions/ckm-matrix.md) with the phases of [neutrino oscillations](neutrino-oscillations.md). *CP violation* discusses the Jarlskog invariant for quarks. *Dirac and Majorana masses* explains why Majorana neutrinos keep two more phases, and *neutrinoless double beta decay* is a process that depends on them.
