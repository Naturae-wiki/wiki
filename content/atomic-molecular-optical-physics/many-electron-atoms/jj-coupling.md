---
id: atomic-molecular-optical-physics/many-electron-atoms/jj-coupling
title: jj coupling
summary: Coupling scheme where each electron's spin and orbit combine first, dominant in heavy atoms.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/ls-coupling]
tags: [jj-coupling, intermediate-coupling, spin-orbit-coupling, heavy-atoms, lead]
aliases: [accoppiamento jj, accoppiamento j-j]
references:
  - title: "Handbook of Basic Atomic Spectroscopic Data, energy levels of neutral lead"
    author: "J. E. Sansonetti and W. C. Martin, NIST"
    url: "https://physics.nist.gov/PhysRefData/Handbook/Tables/leadtable5_a.htm"
    license: "public-domain"
    note: "jj labels, J values and energies of the 6p² and 6p7s levels of neutral lead."
  - title: "NIST Atomic Spectra Database, C I energy levels"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/cgi-bin/ASD/energy1.pl?conf_out=1&term_out=1&level_out=1&j_out=1&lande_out=1&perc_out=1&biblio=1&spectrum=C+I"
    license: "public-domain"
    note: "Energies of the 2p² and 2p3s levels of neutral carbon, used for comparison with lead."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Carbon and lead stand in the same column of the periodic table, and both have two electrons in an outer $p$ subshell. In carbon three of the five levels of this configuration lie within $44\unit{cm^{-1}}$, a close triplet. In lead the same three levels are spread over $10650\unit{cm^{-1}}$, and no triplet can be recognized. The reason is the spin-orbit energy, which is some $250$ times larger in lead. When it exceeds the residual repulsion between the electrons, the order of the steps in [LS coupling](ls-coupling.md) must be reversed. The result is jj coupling.

## The idea in words

In LS coupling the repulsion acts first and ties the orbital momenta together, and the spin-orbit energy is a small correction. In a heavy atom each electron feels a strong magnetic coupling between its own spin and its own orbit. These two form a firm unit with total angular momentum $\vec j$. The repulsion between electrons is then the small correction, and it can only turn the units $\vec j_1$ and $\vec j_2$ against each other. They combine into the total $\vec J$.

The picture to keep in mind is that of two gears. The stronger pair locks first, and the weaker interaction acts on what is already locked.

## Precise statement

With $\vec l_i$ and $\vec s_i$ the orbital and spin angular momenta of electron $i$, define

$$
\vec j_i = \vec l_i+\vec s_i,\qquad \vec J = \sum_i\vec j_i .
$$

The Hamiltonian is the same as before, $H = H_0+H_1+H_\text{SO}$: central field, residual repulsion, and spin-orbit energy $H_\text{SO} = \sum_i\xi(r_i)\,\vec l_i\cdot\vec s_i$. **jj coupling** is the case in which $H_1$ is small compared with $H_\text{SO}$. The steps are:

1. $H_0+H_\text{SO}$ is a sum of one-electron operators. Each subshell $n\ell$ splits into two, with $j = \ell+\tfrac12$ and $j = \ell-\tfrac12$ (only $j=\tfrac12$ for $\ell=0$), holding $2j+1$ electrons each.
2. $H_1$ splits the states with given $j_1$, $j_2$ according to $J$.

A level is written $(j_1,j_2)_J$. In general such a state has no definite $L$ and $S$. An exception is a value of $J$ that occurs only once in the configuration, such as $J=1$ in $p^2$: that level is the same state in both schemes.

The one-electron energy shift follows from $2\,\vec l\cdot\vec s = \vec j^{\,2}-\vec l^{\,2}-\vec s^{\,2}$. With $\zeta = \hbar^2\int\xi P_{n\ell}^2\,\dd r$, an energy, it is

$$
\epsilon_j = \frac\zeta2\left[j(j+1)-\ell(\ell+1)-\tfrac34\right],\qquad
\epsilon_{1/2} = -\zeta,\quad \epsilon_{3/2} = +\tfrac12\zeta\quad(\ell=1).
$$

## Why heavy atoms

The operator $\xi(r)$ is proportional to $(1/r)\,\dd V/\dd r$, which close to the nucleus is proportional to $Z/r^3$. An outer electron feels the unscreened charge $Z$ within a distance of order $a_0/Z$ of the nucleus, where $a_0$ is the Bohr radius. A semiclassical estimate gives a probability of order $1/Z^2$ for finding an outer electron there. The mean of $Z/r^3$ is then of order $Z\cdot Z^3\cdot Z^{-2} = Z^2$. So $\zeta$ of outer electrons grows roughly as $Z^2$ for similar states, while the repulsion between them changes much less. For inner electrons, which see nearly the full charge all the time, the growth is close to $Z^4$, as in a hydrogen-like ion.

## The levels of a p² configuration

**Allowed values of $J$.** For $(\tfrac12,\tfrac32)$ the two electrons are in different subshells, and $J = 1,2$. For two electrons with the same $j$ the Pauli principle keeps only even $J$. In $(\tfrac12,\tfrac12)$ the two electrons must fill both states $m_j = \pm\tfrac12$, so $J=0$. In $(\tfrac32,\tfrac32)$ there are $\binom42 = 6$ states, one with $M=2$, one with $M=1$ and two with $M=0$ (and the negatives), which make $J=2$ and $J=0$. The energies without repulsion are

$$
(\tfrac12,\tfrac12)_0:\ -2\zeta,\qquad (\tfrac12,\tfrac32)_{1,2}:\ -\tfrac12\zeta,\qquad (\tfrac32,\tfrac32)_{2,0}:\ +\zeta .
$$

**Both interactions together.** The two schemes describe the same 15 states, and the true levels lie between the two limits. $H$ conserves $J$, so only levels of equal $J$ mix. Use the LS states as a basis. The previous page gives the diagonal elements, apart from the common energy $F_0$: the terms $^3P$, $^1D$, $^1S$ have repulsion energies $-5F_2$, $+F_2$, $+10F_2$, and $^3P_J$ has spin-orbit energy $-\zeta$, $-\tfrac12\zeta$, $+\tfrac12\zeta$ for $J = 0,1,2$. For $J=0$ and $J=2$ the matrices are

$$
\begin{pmatrix}-5F_2-\zeta & x\\ x& 10F_2\end{pmatrix},\qquad
\begin{pmatrix}-5F_2+\tfrac12\zeta & y\\ y& F_2\end{pmatrix}.
$$

The elements $x$ and $y$ come from $H_\text{SO}$ alone, so we may find them at $F_2=0$, where the eigenvalues must be the jj energies. The determinant is the product of the eigenvalues. For $J=0$ this gives $-x^2 = (-2\zeta)(\zeta)$, so $x^2 = 2\zeta^2$. For $J=2$ it gives $-y^2 = (-\tfrac12\zeta)(\zeta)$, so $y^2 = \tfrac12\zeta^2$. The traces agree too: $-2\zeta+\zeta = -\zeta$ and $-\tfrac12\zeta+\zeta = \tfrac12\zeta$. The energies are

$$
E_{J=1} = -5F_2-\tfrac12\zeta,
$$

$$
E_{J=0} = \tfrac12\left(5F_2-\zeta\right)\pm\sqrt{\tfrac14\left(15F_2+\zeta\right)^2+2\zeta^2},\qquad
E_{J=2} = -2F_2+\tfrac14\zeta\pm\sqrt{\left(3F_2-\tfrac14\zeta\right)^2+\tfrac12\zeta^2}.
$$

![The five levels of a p² configuration against the relative weight t of spin-orbit coupling, from LS coupling at the left to jj coupling at the right; solid lines are J = 0, the dotted line J = 1, dashed lines J = 2. Dots are measured levels: carbon near the left edge, lead at t = 0.61.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/p2-ls-to-jj.svg)

## Worked example: lead

The measured levels of $6p^2$ in lead are, in $\mathrm{cm^{-1}}$,

| Level | $J$ | Measured | Fitted |
|---|---|---|---|
| $(\tfrac12,\tfrac12)$ | 0 | 0 | 0 |
| $(\tfrac12,\tfrac32)$ | 1 | 7819 | 7856 |
| $(\tfrac12,\tfrac32)$ | 2 | 10650 | 10840 |
| $(\tfrac32,\tfrac32)$ | 2 | 21458 | 21321 |
| $(\tfrac32,\tfrac32)$ | 0 | 29467 | 29486 |

The last column comes from the formulas above with $\zeta = 7293\unit{cm^{-1}}$ ($0.90\unit{eV}$) and $F_2 = 918\unit{cm^{-1}}$ ($0.11\unit{eV}$), chosen by least squares. Two parameters reproduce four intervals within $190\unit{cm^{-1}}$.

For carbon the previous page found $\zeta = 28.9$ and $F_2 = 1694\unit{cm^{-1}}$. The ratio of the two values of $\zeta$ is $252$, of the same order as $(82/6)^2 = 187$, while $F_2$ is smaller in lead by a factor of about $1.8$.

**How pure is the coupling?** The lowest eigenvector for $J=0$ is $95\,\%$ $(\tfrac12,\tfrac12)$. In the LS basis the same state is $86\,\%$ $^3P$ and $14\,\%$ $^1S$. The lower $J=2$ level is $93\,\%$ $(\tfrac12,\tfrac32)$, but only $59\,\%$ $^3P$. The jj labels are the better ones, although lead is not at the jj limit. In the variable of the figure, $t = 3\zeta/(15F_2+3\zeta)$, it lies at $0.61$, and carbon at $0.003$. The general case is called **intermediate coupling**.

**A clearer pattern.** In the excited configuration $6p\,7s$ of lead the four levels lie at $34960$ and $35287\unit{cm^{-1}}$, with $J=0,1$, and at $48189$ and $49440\unit{cm^{-1}}$, with $J=2,1$. These are two close pairs, $(\tfrac12,\tfrac12)$ and $(\tfrac32,\tfrac12)$, far apart. The $7s$ electron is mostly farther out, and the part of its repulsion that depends on $J$ is weak. In carbon, $2p\,3s$ shows a triplet and a singlet instead.

## Checks

- **LS limit.** For $\zeta\to0$ the square roots become $\tfrac{15}2F_2$ and $3F_2$, and the energies return to $-5F_2$, $F_2$ and $10F_2$.
- **jj limit.** For $F_2\to0$ they become $\tfrac32\zeta$ and $\tfrac34\zeta$, which gives $-2\zeta$, $\zeta$ and $-\tfrac12\zeta$, $\zeta$.
- **Counting.** The jj levels hold $1+(3+5)+(5+1) = 15$ states, with $J = 0,1,2,2,0$ as in LS coupling. The set of $J$ values cannot depend on the scheme.
- **Centre of gravity.** $1(-2\zeta)+8(-\tfrac12\zeta)+6\zeta = 0$.
- **Dimensions.** $\zeta$ and $F_2$ are both energies, and the wave functions depend on their ratio alone.

## Common mistakes and limits

- **Taking the scheme as a property of nature.** LS and jj states are two bases of one space. With the full matrix, either gives the same energies.
- **Allowing every $J$ for equal $j$.** $(\tfrac12,\tfrac12)_1$ is excluded when both electrons are in the same $np_{1/2}$ subshell. In $6p\,7s$ it is allowed.
- **Assuming that every heavy atom is a pure jj case.** Lead shows that intermediate coupling is needed even at $Z=82$. The comparison that matters is $\zeta$ against the repulsion, so an excited electron far out can produce jj-like patterns in lighter atoms.
- **Using the interval rule.** It holds within an LS term. In lead the first two intervals are $7819$ and $2831\unit{cm^{-1}}$, in ratio $0.36$ instead of $2$.
- **Expecting a perfect fit.** The model keeps one configuration and uses the same radial function for $j=\tfrac12$ and $j=\tfrac32$. In heavy atoms relativity makes these differ.

## Connections

The page starts from [LS coupling](ls-coupling.md) and from the one-electron doublets of [fine structure](../one-electron-atoms/fine-structure.md). Since $S$ is no longer defined, the rule that dipole transitions keep the spin unchanged weakens in heavy atoms, a point taken up in *selection rules*. Inner-shell vacancies of heavy atoms are labelled by $n\ell_j$, as used in *X-ray spectra and Moseley's law*.
