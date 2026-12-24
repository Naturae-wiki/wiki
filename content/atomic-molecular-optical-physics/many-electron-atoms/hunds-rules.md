---
id: atomic-molecular-optical-physics/many-electron-atoms/hunds-rules
title: Hund's rules
summary: Empirical rules that determine the ground term of a configuration from spin, orbital and total angular momentum.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/ls-coupling]
tags: [hunds-rules, term-symbols, exchange, ground-state, fine-structure]
aliases: [regole di Hund]
references:
  - title: "NIST Handbook of Basic Atomic Spectroscopic Data, energy levels of O I, N I and Ti I"
    author: "J. E. Sansonetti and W. C. Martin"
    url: "https://physics.nist.gov/PhysRefData/Handbook/Tables/titaniumtable5.htm"
    license: "public-domain"
    note: "Levels of 2p⁴ of oxygen, 2p³ of nitrogen and 3d²4s² of titanium, from the three tables of this handbook."
  - title: "NIST Atomic Spectra Database, energy levels of neutral atoms"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/PhysRefData/ASD/levels_form.html"
    license: "public-domain"
    note: "Ground levels of the neutral atoms, compared with the rules by script, and the levels of cerium; read from the copies shipped with the Python package PyNeb."
  - title: "Hund's rules"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hund%27s_rules"
    license: "CC-BY-SA-4.0"
    note: "Checked the date (around 1925), the wording of the three rules, the modern explanation of the first and the warning about the order of the excited terms."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An open subshell usually has several terms. The two $2p$ electrons of carbon make $^3P$, $^1D$ and $^1S$; a $3d$ subshell with five electrons has sixteen terms. Which one is the ground state? Friedrich Hund found the pattern in atomic spectra around 1925 and put it into three short rules. They need no integrals, only a count of electrons in boxes. They matter because the ground level fixes the magnetic moment of an atom and is the starting point of its spectrum.

## The idea in words

Draw one box for each orbital of the subshell, labelled by $m_\ell$. Put the electrons in one at a time.

1. Give every electron its own box, with all spins parallel, for as long as empty boxes remain. Then start pairing.
2. Fill the boxes from the largest $m_\ell$ downwards.
3. Orbit and spin end up opposite when the subshell is less than half full, and parallel when it is more than half full.

The first two rules come from the electrostatic repulsion between the electrons, combined with the Pauli principle. The third comes from the much weaker spin-orbit energy. The order of the rules is the order of importance of the interactions in [LS coupling](ls-coupling.md).

## Precise statement

Take a configuration with **one** open subshell $n\ell$ holding $k$ electrons, in an atom where LS coupling is a good description. Among the levels $^{2S+1}L_J$ of this configuration the lowest is found as follows.

1. The largest $S$ allowed by the Pauli principle.
2. For that $S$, the largest $L$ allowed.
3. For that term, $J = |L-S|$ if the subshell is less than half full and $J = L+S$ if it is more than half full. At exactly half filling $L = 0$, so $J = S$ is the single choice.

The number of boxes is $N = 2\ell+1$, and $S$, $L$ and $J$ are dimensionless quantum numbers. The rules then become formulas. If $k\le N$, all spins are parallel and the occupied boxes are $\ell,\ell-1,\dots,\ell-k+1$. Adding up,

$$
S = \frac k2,\qquad L = \sum_{i=0}^{k-1}(\ell-i) = \frac{k(N-k)}2 .
$$

If $k>N$, the first $N$ electrons have total $M_L = 0$. The other $k' = k-N$ have the opposite spin and occupy the boxes from the top again:

$$
S = \frac{2N-k}2,\qquad L = \frac{k'(N-k')}2 .
$$

![Left: boxes filled by Hund's rules for the open subshells of nitrogen, oxygen, titanium and iron, with the resulting S, L, J and ground level. Right: measured terms of the titanium configuration 3d²4s²: triplet F at 223, singlet D at 7255, triplet P at 8547 and singlet G at 12118 per centimetre; solid lines are triplets, dashed lines singlets.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/hunds-rules-filling.svg)

## Where the first two rules come from

**Rule 1.** To first order in the repulsion, two electrons in orbitals $a$ and $b$ contribute the direct integral $J(a,b)$, and also $-K(a,b)$ if their spins are parallel. The exchange integral $K$ is positive, so each parallel pair lowers the energy. With $k\le N$ electrons in separate boxes and all spins parallel there are $k(k-1)/2$ such pairs, the largest possible number. For $p^2$ the LS coupling page found $E(^1D)-E(^3P) = 6F_2>0$.

The usual comment is that parallel spins keep the electrons apart, so they repel less. This is correct when the same orbitals are used for all terms. Accurate calculations, in which each term has its own best orbitals, change the picture. Electrons with parallel spins avoid each other, so each is screened less from the nucleus. The orbitals contract, and the gain is in the attraction to the nucleus. In carbon and in other cases studied, the repulsion between the electrons is even slightly larger in the high-spin term. The rule stands, but the simple explanation of it is incomplete.

**Rule 2.** Two $d$ electrons have two triplet terms, $^3F$ and $^3P$. The method of the previous page gives their first-order energies. The state with both spins up in boxes $2$ and $1$ belongs to $^3F$, so $E(^3F) = J(2,1)-K(2,1)$. The two spin-up states with $M_L=1$, in boxes $(2,-1)$ and $(1,0)$, contain $^3F$ and $^3P$ once each, so their diagonal energies add up to $E(^3F)+E(^3P)$. The angular integrals give

$$
E(^3F) = F_0-8F_2-9F_4,\qquad E(^3P) = F_0+7F_2-84F_4,
$$

$$
E(^3P)-E(^3F) = 15F_2-75F_4 .
$$

For $d$ electrons the radial energies are defined by

$$
F_2 = \frac{R_2}{49},\quad F_4 = \frac{R_4}{441},\qquad
R_q = \frac{e^2}{4\pi\varepsilon_0}\iint\frac{r_<^q}{r_>^{q+1}}P^2P'^2\,\dd r\,\dd r' .
$$

The difference is positive if $R_2>\tfrac59R_4$. This always holds, because $r_</r_>\le1$ makes $R_4\le R_2$. So $^3F$ lies below $^3P$ for any radial function. A common picture for rule 2 is that electrons circulating in the same sense meet less often. It is a memory aid and not a proof.

## Where the third rule comes from

Within a term the spin-orbit operator acts as $A\,\vec L\cdot\vec S/\hbar^2$, and $E_J-E_{J-1} = AJ$. The lowest $J$ is therefore the smallest if $A>0$ and the largest if $A<0$. To find $A$, take the state of the Hund term with $M_S = S$ and $M_L = L$, the one drawn in the boxes. Its mean energy is $A\,LS$. Computed electron by electron, it is $\zeta\sum_im_{\ell i}m_{si}$, where $\zeta>0$ is the spin-orbit energy of one electron.

- **Less than half full.** All $m_s = \tfrac12$, and the sum is $\tfrac12\zeta L$. Hence $A = +\zeta/2S$.
- **More than half full.** The spin-up electrons fill every box and their $m_\ell$ add to zero. The spin-down electrons have $m_s = -\tfrac12$ and carry all of $L$, so the sum is $-\tfrac12\zeta L$. Hence $A = -\zeta/2S$.

The sign change has a simple reading. A subshell with a few missing electrons behaves like one with a few positive holes, and the magnetic energy of a hole has the opposite sign.

## Worked example: four atoms

**Nitrogen, $2p^3$.** Three boxes, three parallel spins: $S = \tfrac32$, $L = 0$, $J = \tfrac32$, that is $^4S_{3/2}$. This is the measured ground level. The other terms, $^2D$ and $^2P$, lie near $19230$ and $28839\unit{cm^{-1}}$, or $2.38$ and $3.58\unit{eV}$.

**Oxygen, $2p^4$.** The fourth electron must pair: $S = 1$, $L = 1$. The subshell is more than half full, so $J = 2$, giving $^3P_2$. The measured levels are $0$, $158.3$ and $227.0\unit{cm^{-1}}$ for $J = 2,1,0$. The order is reversed with respect to carbon, as rule 3 says. The whole width is $3|A|$, so $A = -75.7\unit{cm^{-1}}$ and $\zeta = 2S|A| = 151\unit{cm^{-1}}$, compared with $29\unit{cm^{-1}}$ in carbon.

**Titanium, $3d^2\,4s^2$.** $S = 1$, $L = 2+1 = 3$, $J = 3-1 = 2$: $^3F_2$. The measured levels of $^3F$ are $0$, $170.1$ and $386.9\unit{cm^{-1}}$ for $J = 2,3,4$. The interval rule gives $A = 170.1/3 = 56.7$ and $A = 216.7/4 = 54.2\unit{cm^{-1}}$, two consistent values. The centre of $^3P$ lies $8325\unit{cm^{-1}}$ ($1.03\unit{eV}$) above that of $^3F$, as rule 2 requires.

**Iron, $3d^6\,4s^2$.** Six electrons in five boxes: $S = \tfrac42 = 2$, $k' = 1$, $L = 2$, $J = 4$. The ground level is $^5D_4$.

A script compared the rules with the ground levels tabulated by NIST. For the 64 neutral atoms with one open subshell and an LS label in the tables, from hydrogen to thorium, all three quantum numbers agree. Lead is labelled in jj coupling, and its $J = 0$ agrees too.

## Checks

- **One electron.** For $k=1$, $S = \tfrac12$, $L = \ell$ and $J = \ell-\tfrac12$. This is the lower member of the doublet, as in [fine structure](../one-electron-atoms/fine-structure.md).
- **One hole.** For $k = 2N-1$, $k' = N-1$ and $L = (N-1)/2 = \ell$, with $J = \ell+\tfrac12$. Fluorine, $2p^5$, has the ground level $^2P_{3/2}$.
- **Full subshell.** $k = 2N$ gives $S = L = J = 0$.
- **Symmetry.** $L$ takes equal values for $k$ and $k+N$ electrons: $3d^1$ and $3d^6$ both have $L = 2$.

## Common mistakes and limits

- **Using the rules to order all the terms.** They select the lowest one. In titanium the singlet $^1D$ lies at $7255\unit{cm^{-1}}$, below the triplet $^3P$ at $8547\unit{cm^{-1}}$, although its spin is smaller.
- **Applying them with two open subshells.** Cerium has the configuration $4f\,5d\,6s^2$. The largest $S$ and $L$ for $f$ and $d$ electrons would give $^3H_4$. The measured ground level is $^1G_4$, and $^3H_4$ lies $1279\unit{cm^{-1}}$ higher.
- **Expecting them to choose the configuration.** They work inside a given configuration. Whether an atom prefers $3d^4\,4s^2$ or $3d^5\,4s$ is a separate question, taken up in the *periodic table*.
- **Leaving paired electrons out of $L$.** The spins of a pair cancel in $S$, but both electrons still count in the sum of $m_\ell$.
- **Reading $J = L+S$ for a half-full subshell as a new case.** With $L=0$ both prescriptions coincide.
- **Using them for ions in a crystal without thought.** The field of the neighbours can compete with the spin-orbit energy, and even with the repulsion, and then rule 3 or rule 1 fails.

## Connections

The rules summarize the energies derived in [LS coupling](ls-coupling.md), and rule 1 extends the singlet-triplet splitting of [helium](helium-atom.md). The ground level sets the Landé factor and so the pattern of the [Zeeman effect](../one-electron-atoms/zeeman-effect.md). In solids the same $S$, $L$ and $J$ give the moments of rare-earth ions, used in *paramagnetism*. The *periodic table* uses the parallel-spin energy to explain why nitrogen is harder to ionize than oxygen.
