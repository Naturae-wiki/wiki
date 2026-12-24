---
id: atomic-molecular-optical-physics/many-electron-atoms/ls-coupling
title: LS coupling
summary: Coupling scheme in which orbital and spin angular momenta combine separately before forming the total angular momentum.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/central-field-approximation]
tags: [ls-coupling, term-symbols, angular-momentum, multiplets, lande-interval-rule]
aliases: [accoppiamento LS, accoppiamento di Russell-Saunders]
references:
  - title: "NIST Atomic Spectra Database, C I energy levels"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/cgi-bin/ASD/energy1.pl?conf_out=1&term_out=1&level_out=1&j_out=1&lande_out=1&perc_out=1&biblio=1&spectrum=C+I"
    license: "public-domain"
    note: "Terms, J values and energies of the 2s²2p² and 2s²2p3s configurations of neutral carbon, and the measured Landé factors of the ³P levels."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In the central field approximation an atom with a given electron configuration has one energy. Real atoms with an open subshell usually show several levels for one configuration. In carbon, the ground configuration $1s^2\,2s^2\,2p^2$ has five, spread over $2.7\unit{eV}$. To organize them we need good labels, that is, quantities that are conserved at least approximately. LS coupling, also called Russell-Saunders coupling, supplies such labels for light atoms: the total orbital angular momentum, the total spin, and their sum.

## The idea in words

Two interactions are left out of the central field. The first is the part of the electrostatic repulsion between electrons that the average misses. The second is the spin-orbit energy of each electron. In light atoms the first is much stronger.

The repulsion depends on the relative positions of the electrons, so it exchanges orbital angular momentum between them. It cannot change the total, because rotating all the positions together leaves every distance unchanged. It does not act on the spins, so the total spin is conserved too. The individual orbital momenta lock together into a total $\vec L$, and the spins lock into a total $\vec S$. Then comes the weaker spin-orbit energy. It makes $\vec L$ and $\vec S$ precess slowly around their sum $\vec J$, and splits each level into a few close ones.

## Precise statement

Let $\vec l_i$ and $\vec s_i$ be the orbital and spin angular momenta of electron $i$, in $\mathrm{J\,s}$. Define

$$
\vec L = \sum_i\vec l_i,\qquad \vec S = \sum_i\vec s_i,\qquad \vec J = \vec L+\vec S .
$$

The Hamiltonian is $H = H_0+H_1+H_\text{SO}$, with $H_0$ the central field, $H_1$ the residual repulsion of the [previous page](central-field-approximation.md), and

$$
H_\text{SO} = \sum_i\xi(r_i)\,\vec l_i\cdot\vec s_i,\qquad \xi(r) = \frac1{2m^2c^2}\frac1r\frac{\dd V}{\dd r},
$$

the [fine-structure](../one-electron-atoms/fine-structure.md) operator of each electron in the central potential $V(r)$.

**LS coupling** is the case in which the matrix elements of $H_\text{SO}$ are small compared with the splittings due to $H_1$. Energies are found in three steps:

1. $H_0$ gives the **configuration**.
2. $H_1$ commutes with $\vec L$ and $\vec S$ and splits the configuration into **terms** labelled by $L$ and $S$. A term has $(2L+1)(2S+1)$ states.
3. $H_\text{SO}$ splits each term into **levels** with $J = |L-S|,\dots,L+S$, each with $2J+1$ states.

A level is written $^{2S+1}L_J$, with the letters S, P, D, F for $L = 0,1,2,3$. The number $2S+1$ is the **multiplicity**. For instance $^3P_2$, read "triplet P two", has $S=1$, $L=1$, $J=2$. Full subshells have $L=S=0$ and can be ignored in the count.

## Finding the terms

If the electrons are in different subshells, the usual rule for adding angular momenta gives all combinations. For $2p\,3p$ we have $L = 0,1,2$ and $S = 0,1$: six terms, with $36$ states.

For two electrons in the same subshell the Pauli principle removes some. Take $p^2$. There are six one-electron states, $m_\ell = 1,0,-1$ with spin up or down, and $\binom62 = 15$ ways to fill two of them. Sort the 15 states by $M_L = \sum m_\ell$ and $M_S = \sum m_s$:

| | $M_S=1$ | $M_S=0$ | $M_S=-1$ |
|---|---|---|---|
| $M_L=2$ | 0 | 1 | 0 |
| $M_L=1$ | 1 | 2 | 1 |
| $M_L=0$ | 1 | 3 | 1 |

The rows for negative $M_L$ repeat these. The state with $M_L=2$ needs a term with $L=2$, $S=0$: it is $^1D$, and it uses one state in each row of the middle column. What remains at $M_L=1$, $M_S=1$ needs $^3P$, which uses one state in every cell with $|M_L|\le1$. One state is left at $M_L=M_S=0$: $^1S$. The total is $5+9+1 = 15$. The terms $^3D$, $^1P$ and $^3S$ do not exist for two equivalent $p$ electrons.

## Term energies of a p² configuration

First-order energies follow from the same table. The sum of the diagonal elements of $H_1$ over the states of one cell does not depend on the basis, so it equals the sum of the energies of the terms in that cell. The one-electron part of $H_1$ shifts all 15 states equally, so we leave it out and count only the repulsion between the two $p$ electrons. Let $J(m,m')$ and $K(m,m')$ be the direct and exchange integrals between two $p$ orbitals, as defined for [helium](helium-atom.md). The angular integrations leave two radial parameters, both energies:

$$
F_0 = \frac{e^2}{4\pi\varepsilon_0}\iint\frac1{r_>}P^2P'^2\,\dd r\,\dd r',\qquad
F_2 = \frac1{25}\,\frac{e^2}{4\pi\varepsilon_0}\iint\frac{r_<^2}{r_>^3}P^2P'^2\,\dd r\,\dd r' ,
$$

where $P = P_{2p}(r)$, $P' = P_{2p}(r')$, and $r_<$, $r_>$ are the smaller and larger of $r$, $r'$. The integrals needed are

$$
J(1,1) = J(1,-1) = F_0+F_2,\quad J(1,0) = F_0-2F_2,\quad J(0,0) = F_0+4F_2,\quad K(1,0) = 3F_2 .
$$

Two electrons in orbitals $1$ and $0$ with parallel spins are the $M_L=1$ state of $^3P$. Two in orbital $1$ are the top state of $^1D$. The three states with $M_L=M_S=0$ have direct energies $J(1,-1)$ twice and $J(0,0)$ once. Therefore

$$
E(^3P) = J(1,0)-K(1,0) = F_0-5F_2,\qquad E(^1D) = J(1,1) = F_0+F_2,
$$

$$
E(^1S) = 2J(1,-1)+J(0,0)-E(^3P)-E(^1D) = F_0+10F_2 .
$$

Since $F_2>0$, the triplet is lowest. The ratio $[E(^1S)-E(^1D)]/[E(^1D)-E(^3P)]$ is $9/6 = 1.5$, whatever the radial function.

## Splitting into levels: the interval rule

Within one term $H_\text{SO}$ acts as $A\,\vec L\cdot\vec S/\hbar^2$, where $A$ is an energy, constant for the term. This follows from the Wigner-Eckart theorem, used on the page on [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md): inside a term the vector operators $\vec l_i$ and $\vec s_i$ in the product $\vec l_i\cdot\vec s_i$ can be replaced by $\vec L$ and $\vec S$ times a number. From $\vec J^{\,2} = \vec L^2+\vec S^2+2\vec L\cdot\vec S$,

$$
E_J = \frac A2\big[J(J+1)-L(L+1)-S(S+1)\big],\qquad E_J-E_{J-1} = A\,J .
$$

The second formula is the **Landé interval rule**: neighbouring levels are separated in proportion to the larger $J$.

For $^3P$ of $p^2$ take the state with orbitals $1$ and $0$ and both spins up, $M_L=M_S=1$. The left form gives $A$. The sum over electrons gives $\zeta(1\cdot\tfrac12+0\cdot\tfrac12)$, with $\zeta = \hbar^2\int\xi P^2\,\dd r$ the spin-orbit energy of one $2p$ electron. Hence $A = \zeta/2$.

## Worked example: carbon

The measured levels of $2s^2\,2p^2$, in $\mathrm{cm^{-1}}$ (one electronvolt is $8065.5\unit{cm^{-1}}$), are $0$, $16.4$ and $43.4$ for $^3P_{0,1,2}$, $10192.7$ for $^1D_2$ and $21648.0$ for $^1S_0$.

![Levels of the carbon configuration 2p². Left: one energy for all 15 states in the central field. Middle: the terms ³P, ¹D and ¹S, with 9, 5 and 1 states, split by the repulsion. Right: ³P magnified, with levels at 0, 16.4 and 43.4 per centimetre; the dashed mark shows where the interval rule would put J = 1.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/carbon-2p2-terms.svg)

**Terms.** The centre of $^3P$, weighted by $2J+1$, is $(3\times16.4+5\times43.4)/9 = 29.6\unit{cm^{-1}}$. The gaps are $10163$ and $11455\unit{cm^{-1}}$, and their ratio is $1.13$ instead of $1.5$. The order is right. The first-order theory is only roughly quantitative, because it ignores the mixing of $2s^2\,2p^2$ with other configurations. The first gap gives $F_2\approx1694\unit{cm^{-1}}$.

**Levels.** The width of $^3P$ is $A+2A = 3A$, so $A = 14.5$ and $\zeta = 28.9\unit{cm^{-1}}$. This is about $350$ times smaller than the gap to $^1D$, so LS coupling is an excellent description. The intervals are $16.4$ and $27.0\unit{cm^{-1}}$, with ratio $1.64$ instead of $2$. Mixing between terms is far too weak to explain this. The cause is the magnetic interaction between different electrons, which is not negligible beside $\zeta$ in such a light atom, as in the $2^3P$ level of helium.

**An excited configuration.** In $2p\,3s$ the terms are $^3P$ and $^1P$. The triplet intervals are $19.2$ and $40.5\unit{cm^{-1}}$, with ratio $2.11$, and the singlet lies $1609\unit{cm^{-1}}$ above the triplet's centre.

## Checks

- **Counting.** The levels $J = 0,1,2,2,0$ contain $1+3+5+5+1 = 15$ states.
- **Centre of gravity.** For $L=S=1$ the shifts are $-2A$, $-A$, $+A$, and $1(-2)+3(-1)+5(1) = 0$. Spin-orbit coupling does not move the mean energy of a term.
- **One electron.** With $S=\tfrac12$ and $L=\ell$, $E_J$ is the hydrogen-like doublet of the fine-structure page.
- **Magnetic moment.** For $L=S$ LS coupling predicts a Landé factor $g_J = (1+g_s)/2$ for every $J>0$, where $g_s = 2.0023$ is the electron spin factor. This is $1.5012$. The measured values for $^3P_1$ and $^3P_2$ are $1.5011$ and $1.5010$.

## Common mistakes and limits

- **Listing forbidden terms.** For equivalent electrons use the table of $M_L$ and $M_S$, not free addition.
- **Attributing the singlet-triplet gap to magnetism.** It is electrostatic, through exchange.
- **Assuming that the lowest $J$ is always lowest.** $A$ is positive in the ground term of a shell less than half full and negative in that of a shell more than half full.
- **Treating $L$ and $S$ as exact.** Only $\vec J$ and parity are conserved in a free atom, apart from tiny weak-interaction and nuclear effects. As spin-orbit coupling grows with $Z$, states with equal $J$ from different terms mix.

## Connections

The scheme rests on the [central field approximation](central-field-approximation.md) and on the exchange energy of [helium](helium-atom.md). *Hund's rules* state which term and which $J$ lie lowest. In the [Zeeman effect](../one-electron-atoms/zeeman-effect.md) each level splits with its Landé factor. When the spin-orbit energy exceeds the residual repulsion, *jj coupling* is the better starting point.
