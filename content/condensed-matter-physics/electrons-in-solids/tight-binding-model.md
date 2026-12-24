---
id: condensed-matter-physics/electrons-in-solids/tight-binding-model
title: Tight-binding model
summary: Band structure built from linear combinations of localized atomic orbitals with hopping between neighboring sites.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/blochs-theorem
tags: [condensed-matter, energy-bands, atomic-orbitals, hopping, bandwidth]
aliases: [modello tight-binding, metodo del legame forte]
references:
  - title: Tight binding
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tight_binding
    license: CC-BY-SA-4.0
    note: Checked the on-site, bond and overlap integrals, Bloch's 1928 thesis, the 1954 Slater-Koster method, the range of validity and the relation to Wannier functions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

There are two natural ways to think about an electron in a crystal. One starts from a free electron and adds the ions as a small disturbance. The tight-binding model takes the other road. It starts from isolated atoms, each holding its electrons in its own orbitals, and lets the electrons pass from atom to atom. It works best for electrons that stay close to their nuclei, such as the $d$ electrons of transition metals. It is also the simplest way to see where energy bands come from, and it turns a differential equation into a small set of numbers.

## The idea in words

Two atoms far apart have the same energy levels. Bring them together, and the electron can tunnel from one to the other. The two equal levels split: one combination of the orbitals, with density added between the atoms, goes down, and the other goes up. With three atoms there are three levels, and with $N$ atoms there are $N$.

All these levels stay within a fixed range, because each atom is close to only a few neighbours. When $N$ is of the order of $10^{23}$ they are so dense that they form a continuous **band**. Its width measures how easily an electron moves to a neighbour. A level of the atom becomes a band of the crystal, and what was a splitting becomes a width.

![Left: the levels of an open row of 1, 2, 3, 5 and 10 atoms fill an interval of width 4t, with t the hopping energy, and become a continuous band for an endless row. Right: the band of a row of square wells. The solid line is the tight-binding cosine built from the state of one well, and the circles are the exact result; the dashed line is the level of a single well](../../../figures/condensed-matter-physics/electrons-in-solids/levels-to-band.svg)

## Precise statement

Consider a crystal of $N$ atoms at the points $\vec R$ of a Bravais lattice. Each atom contributes one real orbital $\varphi(\vec r-\vec R)$, normalized, with atomic energy $E_0$. In the simplest form of the model the orbitals on different atoms are treated as orthogonal, and the Hamiltonian $H$ of one electron is described by two energies:

- the **on-site energy** $\varepsilon = \int\varphi(\vec r)\,H\,\varphi(\vec r)\,\dd^3r$, equal to $E_0$ plus a small shift due to the other atoms;
- the **hopping energy** $t$, defined by $-t = \int\varphi(\vec r)\,H\,\varphi(\vec r-\vec\delta)\,\dd^3r$, where $\vec\delta$ joins an atom to a nearest neighbour. Integrals between more distant atoms are set to zero.

With this sign convention $t>0$ for $s$ orbitals in an attractive potential. The energy band is

$$
E(\vec k) = \varepsilon-t\sum_{\vec\delta}e^{\mathrm i\vec k\cdot\vec\delta} ,
$$

where the sum runs over the nearest neighbours and $\vec k$ is the Bloch wave vector. For a chain with spacing $a$, and for a simple cubic lattice with cube edge $a$,

$$
E(k) = \varepsilon-2t\cos ka,\qquad E(\vec k) = \varepsilon-2t(\cos k_xa+\cos k_ya+\cos k_za) .
$$

The **bandwidth**, from the lowest to the highest energy, is $4t$ for the chain and $12t$ for the cubic lattice.

## Derivation

**A Bloch state from orbitals.** A single orbital does not satisfy [Bloch's theorem](blochs-theorem.md), but this combination does:

$$
\psi_{\vec k}(\vec r) = \frac1{\sqrt N}\sum_{\vec R}e^{\mathrm i\vec k\cdot\vec R}\,\varphi(\vec r-\vec R) .
$$

Shift $\vec r$ by a lattice vector $\vec R'$ and rename $\vec R-\vec R'$ as the summation variable. The whole sum is multiplied by $e^{\mathrm i\vec k\cdot\vec R'}$, as the theorem requires. With one orbital per cell there is only one such combination for each $\vec k$, so symmetry alone fixes the state within this set of orbitals.

**Its energy.** With orthogonal orbitals $\psi_{\vec k}$ is normalized, and its mean energy is

$$
E(\vec k) = \frac1N\sum_{\vec R,\vec R'}e^{\mathrm i\vec k\cdot(\vec R-\vec R')}\int\varphi(\vec r-\vec R')\,H\,\varphi(\vec r-\vec R)\,\dd^3r .
$$

The integral depends only on $\vec R-\vec R'$, because the crystal looks the same from every atom. The double sum is $N$ times a single sum. The term $\vec R = \vec R'$ gives $\varepsilon$, each nearest neighbour gives $-t\,e^{\mathrm i\vec k\cdot\vec\delta}$, and the rest vanish. This is the stated formula. For the chain $\delta = \pm a$ and $e^{\mathrm ika}+e^{-\mathrm ika} = 2\cos ka$.

**Bottom and top.** At $k = 0$ all orbitals are added with the same sign. The density between the atoms is enhanced, as in a chemical bond, and for $t>0$ this is the bottom of the band. At $k = \pi/a$ the signs alternate, the wave function vanishes between neighbours, and the energy is highest.

**Overlap.** Orbitals of neighbouring atoms are not exactly orthogonal. Let $s = \int\varphi(\vec r)\varphi(\vec r-\vec\delta)\,\dd^3r$. For the chain, let $\Delta$ be the on-site shift and $-t'$ the integral of the product of two neighbouring orbitals with the potential of all atoms except one of the two. Dividing the energy by the norm gives

$$
E(k) = E_0+\frac{\Delta-2t'\cos ka}{1+2s\cos ka} .
$$

Since $E_0$ is an eigenvalue of the isolated atom, it separates out, and $s$ only multiplies terms that are already small. That is why the simple form works well when $s\ll1$, with $t'$ in the role of $t$.

## Worked example: a row of wells

Take wells $w = 0.8\unit{nm}$ wide and $V_0 = 2\unit{eV}$ deep, separated by barriers $b = 0.4\unit{nm}$ thick, so $a = 1.2\unit{nm}$. This plays the part of a crystal, and its bands are known exactly, from the Kronig-Penney condition of the *periodic potentials* page.

**The orbital.** One well alone has its lowest level at $E_0 = 320.0\unit{meV}$ above its bottom. Outside the well the wave function falls as $e^{-\kappa x}$, where $x$ is the distance from the edge and $\kappa = \sqrt{2m_e(V_0-E_0)}/\hbar = 6.64\unit{nm^{-1}}$. At the edge the probability density is $\varphi_\text{e}^2 = 0.291\unit{nm^{-1}}$.

**The hopping.** The integral of $\varphi(x)\varphi(x-a)$ over one well, times $V_0$, can be done in closed form:

$$
t' = \frac{\hbar^2\kappa}{m_e}\,\varphi_\text{e}^2\,e^{-\kappa b} .
$$

With $\hbar^2/m_e = 0.0762\unit{eV\,nm^2}$ and $e^{-2.656} = 0.0702$ this is $t' = 10.3\unit{meV}$. The overlap is $s = 0.019$ and $\Delta = -0.4\unit{meV}$, both small.

**The band.** The model predicts a width $4t' = 41.3\unit{meV}$. The exact band runs from $299.6$ to $340.9\unit{meV}$, a width of $41.3\unit{meV}$.

| Barrier $b$ | $4t'$ | exact width |
|---|---|---|
| $0.2\unit{nm}$ | $155.9\unit{meV}$ | $155.8\unit{meV}$ |
| $0.4\unit{nm}$ | $41.3\unit{meV}$ | $41.3\unit{meV}$ |
| $0.8\unit{nm}$ | $2.90\unit{meV}$ | $2.90\unit{meV}$ |

The width falls exponentially with distance. This is why inner atomic shells, whose orbitals hardly reach the next atom, form extremely narrow bands, while outer electrons form bands several electronvolts wide.

**Motion.** The velocity is $v = \tfrac1\hbar\,\dd E/\dd k = \tfrac{2ta}\hbar\sin ka$. Its largest value, at $k = \pi/2a$, is $3.8\times10^4\unit{m/s}$. Near $k = 0$, $E\approx\varepsilon-2t+ta^2k^2$, which has the free-electron form $\hbar^2k^2/2m^*$ with $m^* = \hbar^2/2ta^2 = 2.6\,m_e$. Harder hopping means a heavier electron.

## Several orbitals per cell

With $M$ orbitals in each primitive cell there are $M$ Bloch sums for each $\vec k$, and $H$ becomes an $M\times M$ matrix whose eigenvalues are $M$ bands. As an example take a chain of two alternating atoms with on-site energies $\varepsilon\pm\eta$, equal hopping $t$ and cell length $a$. Each atom has one neighbour in its own cell and one in the next, so the matrix is

$$
\begin{pmatrix}\varepsilon+\eta & -t(1+e^{-\mathrm ika})\\ -t(1+e^{\mathrm ika}) & \varepsilon-\eta\end{pmatrix},\qquad
E_\pm = \varepsilon\pm\sqrt{\eta^2+4t^2\cos^2\frac{ka}2} .
$$

The bands are separated by a gap $2\eta$ at $k = \pi/a$. With one electron per atom, two per cell, the lower band is full and the chain is an insulator. The algebra is that of the light and heavy atoms in the vibrations of a diatomic chain.

## Checks

**Dimensions.** $ta^2$ is in $\mathrm{J\,m^2}$, so $\hbar^2/ta^2$ is a mass.

**Isolated atoms.** For $t\to0$ the band shrinks to the level $\varepsilon$, $N$ times degenerate, $v = 0$ and $m^*\to\infty$.

**Finite chain.** For an open row of $N$ atoms the levels are $\varepsilon-2t\cos\frac{j\pi}{N+1}$, with $j = 1,\dots,N$. For $N = 2$ they are $\varepsilon\mp t$, the splitting of a pair. All lie inside the band.

**Centre of the band.** The average of $E(\vec k)$ over the Brillouin zone is $\varepsilon$, since every $e^{\mathrm i\vec k\cdot\vec\delta}$ averages to zero. A full band gains no energy from hopping in this approximation.

## Common mistakes and limits

- **Reading the name as "localized electrons".** The orbitals are localized, but the eigenstates $\psi_{\vec k}$ spread over the whole crystal, however small $t$ is.
- **Assuming that the minimum is always at $\vec k = 0$.** The sign of the hopping depends on the orbitals. For $p$ orbitals pointing along the chain, facing lobes have opposite signs, $t<0$, and the band has its maximum at $k = 0$.
- **Mixing sign conventions.** Many texts write the hopping term with a plus sign.
- **Using too few orbitals.** One orbital per atom suffices only if the band is narrow compared with the distance to the other levels. Broad bands of simple metals are closer to the *Nearly free electron model*.
- **Ignoring repulsion.** Two electrons on the same atom repel each other. If that energy exceeds the bandwidth, a half-filled band can be an insulator, as described by the *Hubbard model*.

In practice the integrals are often not computed but fitted to better calculations or to experiments, following Slater and Koster (1954). Atomic orbitals can also be replaced by Wannier functions, localized and exactly orthogonal combinations of the Bloch states of a band.

## Connections

Felix Bloch used this method in his 1928 thesis, together with the [theorem](blochs-theorem.md) that carries his name. The curvature of the band leads to *Effective mass*. Two sites per cell with unequal hoppings give the *SSH model*, and the honeycomb lattice gives *graphene*.
