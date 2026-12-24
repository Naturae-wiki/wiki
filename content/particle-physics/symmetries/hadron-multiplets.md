---
id: particle-physics/symmetries/hadron-multiplets
title: Hadron multiplets
summary: Octets and decuplets of light mesons and baryons with their masses and quantum numbers.
prerequisites: [particle-physics/symmetries/quark-model]
tags: [particle-physics, hadrons, su3, hyperons, mass-formula]
aliases: [multipletti adronici, ottetto e decupletto barionico]
references:
  - title: Gell-Mann–Okubo mass formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gell-Mann%E2%80%93Okubo_mass_formula
    license: CC-BY-SA-4.0
    note: Checked the mean baryon masses, the 1961 and 1962 origin, the size of the octet discrepancy (about 0.5%) and the use of squared masses for pseudoscalar mesons.
  - title: Eightfold way (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Eightfold_way_(physics)
    license: CC-BY-SA-4.0
    note: Checked the members of the meson octet, the baryon octet and the baryon decuplet.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The lightest hadrons fall into a handful of families of eight, nine or ten particles with the same spin and parity. Each family is a **multiplet** of [flavor SU(3)](flavor-su3.md): its members would have the same mass if the $u$, $d$ and $s$ quarks were interchangeable. This page is a guided catalog of these families. It lists the members with their masses, shows how the masses follow a simple rule, and uses the rule to detect where two particles are mixed.

The picture to keep in mind is a map. Each particle sits at a point with coordinates $(I_3, Y)$, the third component of isospin and the hypercharge. Moving horizontally exchanges $u$ and $d$ quarks and hardly changes the mass. Moving down replaces a light quark by a strange one and costs roughly $120$ to $250\unit{MeV}$ in the baryon families.

## Quantum numbers of a multiplet

A multiplet is labelled by its size and by $J^P$, where $J$ is the spin in units of $\hbar$ and $P$ the parity; a superscript $+$ or $-$ gives the sign of $P$. All members share these. They differ in isospin $I$, its component $I_3$, and strangeness $S$. The charge in units of the elementary charge is

$$
Q = I_3 + \frac Y2,\qquad Y = B + S,
$$

with $B$ the baryon number. Masses are given as energies, in $\mathrm{MeV}$.

![Weight diagrams of the light hadrons with isospin component on the horizontal axis and hypercharge on the vertical axis. Left: spin-0 mesons, a hexagon with neutral pion, eta and eta-prime at the center. Middle: spin-1/2 baryons, a hexagon with neutral Sigma and Lambda at the center. Right: spin-3/2 baryons, a triangle from the four Deltas down to the Omega-minus](../../../figures/particle-physics/symmetries/light-hadron-weight-diagrams.svg)

## The baryons

The [quark model](quark-model.md) predicts exactly two families of baryons without orbital motion: an octet with $J^P = \tfrac12^+$ and a decuplet with $J^P = \tfrac32^+$. Baryons that contain strange quarks but no heavier ones are called **hyperons**. The masses below are averages over each isospin multiplet.

| $J^P$ | Particle | Quarks | $I$ | $S$ | Mean mass ($\mathrm{MeV}$) |
|---|---|---|---|---|---|
| $\tfrac12^+$ | $N$: $p$, $n$ | $uud$, $udd$ | $\tfrac12$ | $0$ | $939$ |
| | $\Lambda$ | $uds$ | $0$ | $-1$ | $1116$ |
| | $\Sigma^+,\Sigma^0,\Sigma^-$ | $uus$, $uds$, $dds$ | $1$ | $-1$ | $1193$ |
| | $\Xi^0,\Xi^-$ | $uss$, $dss$ | $\tfrac12$ | $-2$ | $1318$ |
| $\tfrac32^+$ | $\Delta^{++},\Delta^+,\Delta^0,\Delta^-$ | $uuu$, $uud$, $udd$, $ddd$ | $\tfrac32$ | $0$ | $1232$ |
| | $\Sigma^{*+},\Sigma^{*0},\Sigma^{*-}$ | $uus$, $uds$, $dds$ | $1$ | $-1$ | $1385$ |
| | $\Xi^{*0},\Xi^{*-}$ | $uss$, $dss$ | $\tfrac12$ | $-2$ | $1533$ |
| | $\Omega^-$ | $sss$ | $0$ | $-3$ | $1672$ |

Two particles sit at the center of the octet with the same quarks, $uds$. In the $\Sigma^0$ the $u$ and $d$ quarks have isospin $1$, in the $\Lambda$ they have isospin $0$.

## The mesons

Without orbital motion there are two families of $3\times3 = 9$ mesons, called **nonets**: pseudoscalars with $J^P = 0^-$ and vectors with $J^P = 1^-$. The rows with $S = +1$ and $S = -1$ are antiparticles of each other.

| Quarks | $I$ | $S$ | $0^-$ meson, mass ($\mathrm{MeV}$) | $1^-$ meson, mass ($\mathrm{MeV}$) |
|---|---|---|---|---|
| $u\bar d$, $d\bar u$, $(u\bar u - d\bar d)/\sqrt2$ | $1$ | $0$ | $\pi$, $138$ | $\rho$, $775$ |
| $u\bar s$, $d\bar s$ | $\tfrac12$ | $+1$ | $K^+, K^0$, $496$ | $K^{*+}, K^{*0}$, $894$ |
| $s\bar u$, $s\bar d$ | $\tfrac12$ | $-1$ | $K^-, \bar K^0$, $496$ | $K^{*-}, \bar K^{*0}$, $894$ |
| $u\bar u$, $d\bar d$, $s\bar s$ mixtures | $0$ | $0$ | $\eta$, $548$ | $\omega$, $783$ |
| $u\bar u$, $d\bar d$, $s\bar s$ mixtures | $0$ | $0$ | $\eta'$, $958$ | $\phi$, $1019$ |

Pure SU(3) would split each nonet into an octet and a singlet. The two states with $I = 0$ have identical conserved quantum numbers, so when the symmetry is broken they can mix, and the physical particles are combinations of the two.

## The mass formula of the octet

The strange quark is heavier than the other two. We treat this as a small perturbation, linear in the matrix $\mathcal S = \mathrm{diag}(0,0,1)$ that picks out strange quarks, and ask which masses are allowed. Murray Gell-Mann (1961) and Susumu Okubo (1962) found the answer, now called the **Gell-Mann–Okubo formula**.

An octet can be written as a traceless $3\times3$ matrix, $\Phi_{ij}$, whose row index transforms like a quark and whose column index like an antiquark. For the baryons,

$$
\Phi = \begin{pmatrix}
\frac{\Sigma^0}{\sqrt2}+\frac{\Lambda}{\sqrt6} & \Sigma^+ & p\\
\Sigma^- & -\frac{\Sigma^0}{\sqrt2}+\frac{\Lambda}{\sqrt6} & n\\
\Xi^- & \Xi^0 & -\frac{2\Lambda}{\sqrt6}
\end{pmatrix}.
$$

Each symbol stands for the amplitude of that particle. (The positions follow from $I_3$ and $Y$; for instance the entry in row $u$, column $\bar s$ has $I_3 = \tfrac12$, $Y = 1$, the labels of the proton.) To first order the mass must be built from one $\Phi$, one $\Phi^\dagger$ and at most one $\mathcal S$, combined so that the result does not change under SU(3) when $\mathcal S$ is transformed too. There are three such traces:

$$
M = M_0\operatorname{tr}(\Phi^\dagger\Phi) + m_1\operatorname{tr}(\Phi^\dagger\mathcal S\Phi) + m_2\operatorname{tr}(\Phi^\dagger\Phi\,\mathcal S).
$$

(A fourth candidate, $\operatorname{tr}\Phi$ times something, vanishes because $\Phi$ is traceless.) The constants $M_0$, $m_1$, $m_2$ are energies. The first trace gives $M_0$ to every member. The second is the sum of the squared moduli in the third **row**, which contains $\Xi^-$, $\Xi^0$ and the $\Lambda$ with weight $(2/\sqrt6)^2 = \tfrac23$. The third is the same for the third **column**, which contains $p$, $n$ and again the $\Lambda$ with weight $\tfrac23$. Therefore

$$
M_\Sigma = M_0,\qquad M_\Xi = M_0 + m_1,\qquad M_N = M_0 + m_2,\qquad M_\Lambda = M_0 + \tfrac23(m_1+m_2).
$$

Four masses depend on three constants, so one relation must hold. Both $2(M_N+M_\Xi)$ and $3M_\Lambda+M_\Sigma$ equal $4M_0 + 2(m_1+m_2)$, hence

$$
\frac{M_N + M_\Xi}{2} = \frac{3M_\Lambda + M_\Sigma}{4}.
$$

The same content is often written for a general multiplet as

$$
M = a_0 + a_1 Y + a_2\Big[I(I+1) - \tfrac14Y^2\Big].
$$

In the decuplet $I = 1 + Y/2$, and the bracket becomes $2 + \tfrac32Y$, linear in $Y$. The formula then reduces to equal spacing, the rule derived in [flavor SU(3)](flavor-su3.md).

## Worked example: testing the formula

**Baryons.** With the masses of the table, the left side is $(939+1318)/2 = 1128.5\unit{MeV}$ and the right side $(3\times1116+1193)/4 = 1135.3\unit{MeV}$. They differ by $7\unit{MeV}$, or $0.6\,\%$, although the masses themselves spread over $379\unit{MeV}$.

![Mean baryon masses against hypercharge. The octet masses 939, 1116, 1193 and 1318 MeV lie almost on the levels of the fitted mass formula; the decuplet masses 1232, 1385, 1533 and 1672 MeV lie close to a straight line that predicts the last one at 1684 MeV](../../../figures/particle-physics/symmetries/baryon-mass-pattern.svg)

**Pseudoscalar mesons.** Now $K$ and $\bar K$ are antiparticles and have equal masses. The relation is applied to squared masses, which are what the quark masses shift in proportion for these very light mesons. It predicts the mass $m_8$ of the $I=0$ member of the octet:

$$
m_8^2 = \frac{4m_K^2 - m_\pi^2}{3} = \frac{4(496)^2 - (138)^2}{3}\unit{MeV^2},\qquad m_8 \approx 567\unit{MeV}.
$$

The $\eta$ has $548\unit{MeV}$, only $3\,\%$ less: it is mostly the octet state, with a small admixture of the singlet.

**Vector mesons.** The same formula with $K^*$ and $\rho$ gives $m_8 \approx 930\unit{MeV}$, well inside the interval between $\omega$ ($783$) and $\phi$ ($1019$). Neither is the octet state; the mixing is strong. If the octet state is $|8\rangle = \cos\theta\,|\phi\rangle + \sin\theta\,|\omega\rangle$, its squared mass is $m_8^2 = m_\phi^2\cos^2\theta + m_\omega^2\sin^2\theta$, which gives $\theta \approx 40^\circ$. The value for which $\phi$ is purely $s\bar s$ is $\arctan(1/\sqrt2) = 35.3^\circ$. The $\phi$ is therefore almost pure $s\bar s$. This helps explain why it decays mostly into $K\bar K$, although that channel has very little energy to spare, rather than into pions.

## Checks

- **Charges.** $\Xi^-$: $Q = -\tfrac12 + \tfrac12(1-2) = -1$. $\Omega^-$: $Q = 0 + \tfrac12(1-3) = -1$. The script of the first figure checks every member.
- **Limiting case.** For $m_1 = m_2 = 0$ all octet masses are equal to $M_0$.
- **Stability.** The strong interaction conserves strangeness and baryon number, so the $\Omega^-$ could decay strongly only into a set of hadrons with $S = -3$ and $B = 1$. The lightest is $\Xi\bar K$, of mass $1318+496 = 1814\unit{MeV}$, more than $1672$. It must decay through the weak interaction and lives about $10^{-10}\unit{s}$. The other nine members of the decuplet have open strong channels, such as $\Delta\to N\pi$, and last between about $5\times10^{-24}$ and $10^{-22}\unit{s}$.

## Common mistakes

- **Expecting antiparticles in the baryon octet.** A meson multiplet contains its own antiparticles. A baryon multiplet does not; the antibaryons form separate multiplets.
- **Confusing $\Sigma^0$ with $\Lambda$.** Same quarks, different isospin. The $\Sigma^0$ is $77\unit{MeV}$ heavier and decays electromagnetically to $\Lambda\gamma$.
- **Reading $\Sigma^*$ as an excited orbital state.** The members of the decuplet have $L = 0$; what differs from the octet is the alignment of the quark spins.
- **Ignoring charge splittings when quoting precise tests.** Isospin partners differ by up to about $8\unit{MeV}$ ($\Sigma^-$ against $\Sigma^+$), the same size as the violation of the octet formula.
- **Taking the formula as exact.** It is first order in the strange quark mass, and second-order terms are expected.

## Connections

This page completes the sequence [isospin](particle-isospin.md), [flavor SU(3)](flavor-su3.md), [quark model](quark-model.md). The general statement behind the counting of traces is the [Wigner-Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md) for SU(3). Kaons return in *K and B mesons*, where the weak interaction mixes $K^0$ with $\bar K^0$, and the special role of the light pseudoscalars is the subject of *chiral symmetry*.
