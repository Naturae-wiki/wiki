---
id: particle-physics/symmetries/flavor-su3
title: Flavor SU(3)
summary: Approximate symmetry among up, down and strange quarks organizing hadrons into multiplets.
prerequisites: [particle-physics/symmetries/particle-isospin]
tags: [particle-physics, symmetry, su3, flavor, hypercharge]
aliases: [SU(3) di sapore, simmetria unitaria di sapore, via dell'ottetto]
references:
  - title: Eightfold way (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Eightfold_way_(physics)
    license: CC-BY-SA-4.0
    note: "Checked the 1961 proposals of Gell-Mann and Ne'eman, the members of the octets and the decuplet, the 1962 omega-minus prediction and 1964 discovery."
  - title: Gell-Mann–Okubo mass formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gell-Mann%E2%80%93Okubo_mass_formula
    license: CC-BY-SA-4.0
    note: Checked the mean masses of the baryon octet and decuplet and the equal-spacing rule of the decuplet.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Isospin](particle-isospin.md) treats the up and down quarks as two states of one object. Flavor SU(3) extends the idea to three: the up, down and strange quarks become three states of one object, and the strong interaction is assumed not to care, to a first approximation, which of the three it acts on. **Flavor** is the name for the label that tells one kind of quark from another. The reward is a classification. Isospin multiplets that look unrelated, such as the nucleons, the $\Sigma$, the $\Lambda$ and the $\Xi$, turn out to be the rows of one larger pattern with eight members. The price is accuracy: the strange quark is noticeably heavier than the other two, so the symmetry is broken at the level of tens of percent, against about one percent for isospin.

Murray Gell-Mann and Yuval Ne'eman proposed the scheme independently in 1961, before quarks had been suggested. Gell-Mann called it the *eightfold way*, after the groups of eight. This page uses quarks from the start, because they make the mathematics concrete.

## The idea in words

An isospin multiplet is a row of states, labelled by one number, $I_3$. Turning a $u$ into a $d$ moves one step along the row. With a third quark there are more moves: a $u$ can also become an $s$, and so can a $d$. These moves lead out of the row, to states of different strangeness. The states therefore fill a plane, with $I_3$ along one axis and a second label, the hypercharge $Y$, along the other. The allowed patterns are triangles and hexagons, and a multiplet is a whole pattern: if one member exists, the symmetry demands all of them.

## Precise statement

Collect the three light quarks in a column $q = (u, d, s)^T$. A flavor transformation is

$$
q \to U q,\qquad U = \exp\Big(i\sum_{a=1}^{8}\theta_a F_a\Big),
$$

where $U$ is a unitary $3\times3$ matrix of determinant one, an element of the group [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md), the $\theta_a$ are eight real, dimensionless angles, and the generators $F_a = \lambda_a/2$ are half the Gell-Mann matrices. The transformation is **global**: the same $U$ applies at every point of space and time. On a hadron, $F_a$ denotes the sum of the operators acting on its quarks. Antiquarks transform with the complex conjugate matrix $U^*$.

**Flavor SU(3) symmetry** says that the strong Hamiltonian $H_s$ commutes with all eight generators:

$$
[H_s, F_a] \approx 0,\qquad a = 1,\dots,8 .
$$

The sign $\approx$ is a reminder that the relation is approximate. Two generators are diagonal and give the labels of the states:

$$
I_3 = F_3,\qquad Y = \frac{2}{\sqrt3}F_8 .
$$

The table lists the labels of the quarks. All are pure numbers; the charge $Q = I_3 + Y/2$ is in units of the elementary charge, and $Y = B + S$, with $B = \tfrac13$ the baryon number of a quark and $S$ the strangeness. By convention the strange quark has $S = -1$.

| Quark | $I$ | $I_3$ | $Y$ | $S$ | $Q$ |
|---|---|---|---|---|---|
| $u$ | $\tfrac12$ | $+\tfrac12$ | $+\tfrac13$ | $0$ | $+\tfrac23$ |
| $d$ | $\tfrac12$ | $-\tfrac12$ | $+\tfrac13$ | $0$ | $-\tfrac13$ |
| $s$ | $0$ | $0$ | $-\tfrac23$ | $-1$ | $-\tfrac13$ |

The other six generators combine into three pairs of ladder operators. $I_-$ changes $u$ into $d$ and is the familiar isospin operator; $V_-$ changes $u$ into $s$; $U_-$ changes $d$ into $s$. Their conjugates $I_+$, $V_+$, $U_+$ do the reverse. Reading the steps off the table, $V_-$ shifts $(I_3, Y)$ by $(-\tfrac12, -1)$ and $U_-$ shifts it by $(+\tfrac12, -1)$.

## Where the multiplets come from

**A quark and an antiquark.** The nine products $q_i\bar q_j$ contain one combination that no transformation changes, $(u\bar u + d\bar d + s\bar s)/\sqrt3$, since $\sum_i q_i\bar q_i$ is multiplied by $UU^\dagger = 1$. The remaining eight mix among themselves. In symbols, $\mathbf 3\otimes\bar{\mathbf 3} = \mathbf 8\oplus\mathbf 1$, where a bold number names a multiplet by its size. Mesons should therefore come in octets and singlets.

**Three quarks.** There are $3^3 = 27$ ordered products $q_1q_2q_3$. We can sort them into multiplets by counting.

1. Permuting the three quarks commutes with flavor transformations, so states with different permutation symmetry never mix.
2. The totally symmetric states are fixed by saying how many $u$, $d$ and $s$ they contain. There are ten choices: $uuu$, $ddd$, $sss$, six of the type $uud$, and $uds$. They form a **decuplet**, $\mathbf{10}$. Every one can be reached from $uuu$ with the ladder operators.
3. There is only one totally antisymmetric state, the one with all three quarks different: a singlet, $\mathbf 1$.
4. This leaves $27 - 10 - 1 = 16$ states. The product count at each point of the plane is $1$ for $uuu$, $3$ for $uud$ and $6$ for $uds$. Removing the decuplet leaves $0$, $2$ and $5$; removing the singlet leaves $0$, $2$ and $4$. This is exactly two copies of a pattern with one state at each of six points and two at the center: two octets.

$$
\mathbf 3\otimes\mathbf 3\otimes\mathbf 3 = \mathbf{10}\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf 1 .
$$

![Left: the ten weights of three light quarks in the plane of isospin component and hypercharge, each circle showing how many of the 27 products sit there, 1 at the corners, 3 on the edges and 6 at the center. Right: the same states sorted into a triangular decuplet, a singlet and two hexagonal octets with a doubly occupied center](../../../figures/particle-physics/symmetries/three-quark-weights.svg)

The spin-$\tfrac12$ baryons fill an octet and the lightest spin-$\tfrac32$ baryons fill a decuplet. Why nature uses only one octet, and no light singlet, is answered by the *quark model*, which adds spin.

## Worked example 1: walking through the decuplet

Start from $\Delta^{++} = uuu$ and apply $V_-$, which acts on each quark in turn:

$$
V_-\,|uuu\rangle = |suu\rangle + |usu\rangle + |uus\rangle .
$$

The three terms are orthogonal, so the norm is $\sqrt3$ and the normalized state is

$$
|\Sigma^{*+}\rangle = \frac{|suu\rangle + |usu\rangle + |uus\rangle}{\sqrt3} .
$$

Its labels are $I_3 = \tfrac32 - \tfrac12 = 1$ and $Y = 1 - 1 = 0$, so $Q = 1$, as for two $u$ quarks and an $s$: $\tfrac23+\tfrac23-\tfrac13 = 1$. Two more steps give $\Xi^{*0}$ (one $u$, two $s$) and finally $sss$, with $I_3 = 0$, $Y = -2$, $S = -3$ and $Q = -1$. If the first state exists, so must this last one.

## Worked example 2: broken symmetry and the omega-minus

If the symmetry were exact, all ten masses would be equal. The main source of breaking is the strange quark mass. To first order, treat it as a small perturbation that acts on one quark at a time through the matrix $\mathcal S = \mathrm{diag}(0,0,1) = \tfrac13\mathbb 1 - Y$, which picks out strange quarks.

Write a decuplet state as a normalized, totally symmetric array of coefficients $T^{ijk}$. The mass shift must be built from one $T$, one conjugate $T^*$ and one $\mathcal S$, with all indices summed in pairs. Because $T$ is symmetric it does not matter which index $\mathcal S$ touches, so there is a single possibility:

$$
\delta M \propto \sum_{i,j,k,l} T^{*}_{ijl}\,\mathcal S_{lk}\,T^{ijk} = \frac{n_s}{3},
$$

where $n_s$ is the number of strange quarks. The sum is the probability that the last index is $s$, and by symmetry this is $n_s/3$. With $n_s = 1 - Y$ in the decuplet, the masses must be equally spaced:

$$
M = M_\Delta + n_s\,\delta ,
$$

with $\delta$ an energy that symmetry alone does not fix. The measured mean masses, in energy units, are $1232\unit{MeV}$ for $\Delta$, $1385\unit{MeV}$ for $\Sigma^*$ and $1533\unit{MeV}$ for $\Xi^*$. The steps are $153$ and $148\unit{MeV}$, with mean $\delta = 150.5\unit{MeV}$, and the prediction for the tenth member is

$$
M_\Omega = 1533 + 150.5 \approx 1684\unit{MeV}.
$$

Gell-Mann predicted this particle in 1962. The $\Omega^-$ was reported in 1964, with the predicted charge and strangeness and a mass now known to be $1672\unit{MeV}$, within $1\,\%$ of the estimate.

## Checks and limits

- **Size of the breaking.** In the baryon octet the masses run from $939\unit{MeV}$ (nucleon) to $1318\unit{MeV}$ ($\Xi$). The spread, $379\unit{MeV}$, is $33\,\%$ of the mean mass $1151\unit{MeV}$. The corresponding figure for isospin, the neutron–proton difference, is $0.14\,\%$.
- **Limiting case.** For $\delta\to0$ the decuplet is degenerate, and the exact symmetry is recovered. If only $m_u = m_d$ is kept, SU(3) reduces to isospin together with conserved hypercharge, and each multiplet splits into its rows.
- **Dimensions.** $\delta M$ and $\delta$ are energies; $n_s$, $I_3$ and $Y$ are pure numbers.
- **Where it is poor.** The pion ($138\unit{MeV}$) and the kaon ($496\unit{MeV}$) belong to the same octet, yet differ by a factor of $3.6$. For these mesons the mass is not a large common value plus a small shift, and the first-order argument applies better to squared masses.

## Common mistakes

- **Confusing flavor SU(3) with color SU(3).** The group is the same but the symmetries are unrelated. Flavor is approximate and mixes $u$, $d$, $s$; color is an exact symmetry that mixes the three color states of a quark of one flavor.
- **Expecting the symmetry to explain why there are three quarks.** Three is only the number of quarks that are light compared with the typical energies of the strong interaction. Extending the group to include charm gives a useful classification but a very badly broken symmetry.
- **Reading $uus$ as one state.** Three orderings exist, and different combinations of them belong to the decuplet ($\Sigma^{*+}$) and to the octets ($\Sigma^+$).
- **Taking the hypercharge here for the weak hypercharge** of the electroweak theory. They share a name and a formula of the same shape, but are different quantities.
- **Assuming that all interactions respect it.** Electromagnetism distinguishes $u$ from $d$ and $s$, and the weak interaction changes flavor.

## Connections

The page extends [isospin](particle-isospin.md) with the group theory of [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md); the plane diagrams are examples of [roots and weights](../../algebra/lie-groups-and-lie-algebras/roots-and-weights.md), and the sorting by permutation symmetry is done in general with [Young tableaux](../../algebra/group-theory/permutation-group-and-young-tableaux.md). The *quark model* combines these multiplets with spin, and *hadron multiplets* lists their members and derives the mass formula of the octet. The *CKM matrix* describes how the weak interaction mixes the flavors, and *chiral symmetry* explains why the pions and kaons are so light.
