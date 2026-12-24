---
id: physical-chemistry/quantum-chemistry/huckel-method
title: "Hückel method"
summary: "A simple molecular orbital model of conjugated pi systems as a matrix eigenvalue problem, applied to ethene, butadiene and benzene."
prerequisites: [general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation, atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [quantum-chemistry, huckel-method, molecular-orbitals, conjugation, pi-electrons, eigenvalue-problem]
aliases: ["Metodo di Hückel", "Teoria di Hückel degli orbitali molecolari", "Metodo HMO"]
references:
  - title: "Hückel method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/H%C3%BCckel_method"
    license: "CC-BY-SA-4.0"
    note: "Proposal of 1930, levels of ethene, butadiene, hexatriene and benzene, values of beta from the ethene pi bond, benzene resonance energy and spectra, bond lengths 133 and 140 pm."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average length of the C-C single bond, 154 pm."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Buta-1,3-diene, $\mathrm{CH_2{=}CH{-}CH{=}CH_2}$, is drawn with two double bonds separated by a single one. Its four $p$ orbitals, however, stand side by side along the whole chain, and nothing in the molecule tells the electrons to stop at the end of a double bond. How far do they spread, and what do they gain by it?

The **Hückel method**, proposed by Erich Hückel in 1930, answers with very little arithmetic. It keeps only the π electrons, describes the molecule by a list of which atoms are neighbours, and turns that list into a matrix. The eigenvalues of the matrix are the orbital energies, and the eigenvectors tell where the electrons are. The picture to keep in mind is a row of identical boxes with a small door between each box and the next: an electron can sit in a box or pass through a door, and the pattern of doors decides everything.

## The approximations

Take a planar conjugated molecule. Each carbon uses three $sp^2$ hybrids for its [σ bonds](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md) and keeps one $p$ orbital perpendicular to the plane. The $p$ orbitals change sign on reflection in the plane and the σ orbitals do not, so the two sets do not mix. This separation is justified by symmetry. What follows is a set of simplifications.

Number the $n$ conjugated atoms and let $\phi_i$ be the normalised $p$ orbital of atom $i$. Each π orbital is a combination $\psi=\sum_i c_i\phi_i$, as on the page on [LCAO](../../atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding.md). With $h$ the effective Hamiltonian of one electron:

- the Coulomb integral $\int\phi_i h\phi_i\,\dd^3r$ has the same value $\alpha$ for every carbon atom;
- the resonance integral $\int\phi_i h\phi_j\,\dd^3r$ is $\beta$ if $i$ and $j$ are bonded neighbours, and zero otherwise;
- the overlap $\int\phi_i\phi_j\,\dd^3r$ is zero for $i\neq j$.

Both $\alpha$ and $\beta$ are energies, and both are negative. The method does not calculate them: they are parameters, to be fitted to experiment.

## From the energy to a matrix

By the variational principle, the best coefficients make the mean energy stationary. With the integrals above,

$$
E=\frac{\sum_{i,j}c_iH_{ij}c_j}{\sum_i c_i^2},
\qquad H_{ij}=\begin{cases}\alpha & i=j\\ \beta & i,j\ \text{bonded}\\ 0&\text{otherwise.}\end{cases}
$$

Multiply by the denominator, differentiate with respect to $c_i$ and set $\partial E/\partial c_i=0$. Since $H$ is symmetric, the two equal terms on the right add up and

$$
2E\,c_i=2\sum_jH_{ij}c_j\quad\Rightarrow\quad Hc=E\,c .
$$

This is an ordinary [eigenvalue problem](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). Write $H=\alpha\mathbb 1+\beta A$, where the **adjacency matrix** $A$ has $1$ for each bonded pair and $0$ elsewhere. If $\varepsilon$ is an eigenvalue of $A$, the orbital energy is

$$
E=\alpha+\varepsilon\beta ,
$$

and the eigenvectors of $H$ and $A$ coincide. Everything special to a molecule is in the pure number $\varepsilon$. Because $\beta<0$, a *positive* $\varepsilon$ means an energy below $\alpha$, a bonding orbital.

## Ethene and butadiene

**Ethene.** The matrix $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has eigenvalues $\pm1$. The two π electrons occupy the lower orbital, with total energy $2\alpha+2\beta$.

**Butadiene.** Row by row, $Ac=\varepsilon c$ reads

$$
c_2=\varepsilon c_1,\qquad c_1+c_3=\varepsilon c_2,\qquad c_2+c_4=\varepsilon c_3,\qquad c_3=\varepsilon c_4 .
$$

The chain is unchanged if read from the other end, so each solution is either symmetric ($c_4=c_1$, $c_3=c_2$) or antisymmetric ($c_4=-c_1$, $c_3=-c_2$). Put these in the first two equations:

$$
\text{symmetric: } \varepsilon^2-\varepsilon-1=0,\qquad\text{antisymmetric: } \varepsilon^2+\varepsilon-1=0 .
$$

The solutions are $\varepsilon=\frac{1\pm\sqrt5}2$ and $\varepsilon=\frac{-1\pm\sqrt5}2$, that is $1.618$, $0.618$, $-0.618$ and $-1.618$. Four electrons fill the first two levels, and the total π energy is

$$
E_\pi=2(\alpha+1.618\beta)+2(\alpha+0.618\beta)=4\alpha+4.472\beta .
$$

Two isolated double bonds would have $4\alpha+4\beta$. The difference, $0.472\beta$, is the **delocalisation energy**: conjugation stabilises the molecule, but by little.

Normalising with $\sum c_i^2=1$, the two occupied orbitals are

$$
\psi_1:(0.372,\,0.602,\,0.602,\,0.372),\qquad \psi_2:(0.602,\,0.372,\,-0.372,\,-0.602).
$$

![Left: pi levels of ethene, butadiene and benzene on a common scale; solid levels lie below the energy alpha of an isolated p orbital and hold two electrons each, dashed ones lie above it and are empty. Right: the four pi orbitals of butadiene. The area of each circle is proportional to the squared coefficient, filled and open circles have opposite signs, and dashed vertical lines mark sign changes, which go from none to three as the energy rises.](../../../figures/physical-chemistry/quantum-chemistry/huckel-levels-and-butadiene-orbitals.svg)

## Any chain and any ring

For $n$ atoms in a row, the equation for an inner atom is $c_{j-1}+c_{j+1}=\varepsilon c_j$. Try $c_j=\sin j\theta$. Since $\sin(j-1)\theta+\sin(j+1)\theta=2\cos\theta\,\sin j\theta$, it works with $\varepsilon=2\cos\theta$. The end atoms obey the same equation if we add imaginary atoms $0$ and $n+1$ with zero coefficient. The first condition holds by itself, and the second requires $(n+1)\theta=k\pi$:

$$
E_k=\alpha+2\beta\cos\frac{k\pi}{n+1},\qquad k=1,2,\dots,n .
$$

These are standing waves like those of a string fixed at its ends, one atom beyond the chain on either side. With $n=4$ the formula returns the values found above.

For a ring, atom $n+1$ *is* atom $1$. The travelling waves $c_j=e^{ij\theta}$ solve the equation when $n\theta=2\pi k$:

$$
E_k=\alpha+2\beta\cos\frac{2\pi k}{n},\qquad k=0,\pm1,\pm2,\dots
$$

with $n$ distinct values of $k$ in all. Opposite values of $k$ have the same energy, so levels come in pairs except the lowest and, if $n$ is even, the highest.

**Benzene** has $\varepsilon=2,1,1,-1,-1,-2$. Its six electrons give $E_\pi=2(\alpha+2\beta)+4(\alpha+\beta)=6\alpha+8\beta$, against $6\alpha+6\beta$ for three separate double bonds. The delocalisation energy is $2\beta$, more than four times that of butadiene. Closing the ring makes the difference: open hexatriene, with the same six electrons, gains only $0.988\beta$.

## Charges and bond orders

The eigenvectors carry as much information as the energies. If orbital $\psi_k$ holds $N_k$ electrons and has coefficients $c_{ki}$, define

$$
q_i=\sum_kN_k\,c_{ki}^2,\qquad p_{ij}=\sum_kN_k\,c_{ki}c_{kj} .
$$

The first is the number of π electrons on atom $i$. The second, for bonded atoms, is the **π bond order**: $1$ in ethene, $0$ for no π bond. In butadiene, $q_i=1$ on each atom, and

$$
p_{12}=2(0.372\times0.602+0.602\times0.372)=0.894,\qquad
p_{23}=2(0.602^2-0.372^2)=0.447 .
$$

The central bond, "single" on paper, has almost half a π bond, and the outer ones have slightly less than one. In benzene all six bonds have $p=2/3$.

**From bond orders to lengths.** Fix a straight line with two known molecules: ethene, $p=1$ and $133\unit{pm}$; benzene, $p=0.667$ and $140\unit{pm}$. The slope is $-21\unit{pm}$ per unit of bond order. For butadiene it predicts about $135\unit{pm}$ for the outer bonds and $145\unit{pm}$ for the central one. The central bond is thus expected to be longer than in benzene and clearly shorter than the $154\unit{pm}$ of an ordinary C–C bond. Not all of that shortening is due to π electrons: a σ bond between $sp^2$ carbons is also shorter than one between $sp^3$ carbons.

## Checks, and the value of beta

**Consistency.** The trace of $A$ is zero, so the eigenvalues must add to zero, as they do in every example. The π energy can also be written $\sum_iq_i\alpha+2\beta\sum_\text{bonds}p_{ij}$. For butadiene, $4\alpha+2\beta(0.894+0.447+0.894)=4\alpha+4.47\beta$, as before.

**Long chains.** For even $n$ the gap between the highest occupied and the lowest empty orbital is

$$
\Delta E=4|\beta|\sin\frac{\pi}{2(n+1)} ,
$$

which gives $2|\beta|$, $1.236|\beta|$ and $0.890|\beta|$ for two, four and six carbons. The trend is right: longer conjugated chains absorb light of longer wavelength, and long enough ones are coloured. The limit is wrong. The formula goes to zero for an infinite chain, whereas real polyenes keep a gap. Their bonds alternate in length, so a single $\beta$ for all is no longer adequate.

**A number for beta.** Different experiments give different answers:

| Property used | $\lvert\beta\rvert$ in $\mathrm{kJ/mol}$ |
|---|---|
| π bond energy of ethene, $2\lvert\beta\rvert$ | 136 |
| resonance energy of benzene, $2\lvert\beta\rvert$ | 75 |
| ultraviolet spectrum of benzene | up to about 290 |

The spread is not an experimental error. It shows that $\beta$ absorbs whatever the model leaves out: σ bonds that stretch or shrink, repulsion between electrons, overlap. A value is useful only for comparing similar quantities. With $75\unit{kJ/mol}$, for example, the delocalisation energy of butadiene is estimated at $0.472\times75=36\unit{kJ/mol}$, an order of magnitude and not a prediction.

## Common mistakes and limits

- **Getting the sign wrong.** $\beta$ is negative, so $\alpha+2\beta$ is the *lowest* level of benzene, and a delocalisation energy of $+2\beta$ is a stabilisation.
- **Including atoms that are not conjugated.** An $sp^3$ carbon has no $p$ orbital to offer and does not enter the matrix.
- **Confusing atoms and electrons.** The matrix depends on the atoms. The number of electrons enters only when the levels are filled, so the allyl cation, radical and anion share the same three levels.
- **Believing that overlap is really zero.** For neighbouring carbon $2p$ orbitals at $140\unit{pm}$, Slater orbitals give $S\approx0.24$. If overlap is kept between neighbours, the levels of ethene become $(\alpha\pm\beta)/(1\pm S)$: the antibonding level rises more than the bonding one falls, while the coefficients keep their pattern.
- **Asking for spin.** Repulsion between electrons does not appear, so the method gives the same energy to singlet and triplet states of one configuration.
- **Moving to other atoms without care.** For N or O, $\alpha$ and $\beta$ need different values, and charges are then less reliable.

## Connections

The method applies [LCAO](../../atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding.md) to many atoms and explains the delocalisation that [localised π bonds](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md) can only suggest. *Aromaticity* uses the ring levels to justify the $4n+2$ rule, and *pericyclic reactions* use the signs of the highest occupied orbital. In a crystal the infinite chain becomes the *tight-binding model*, with a band of width $4|\beta|$. The next step in accuracy is *Roothaan equations and basis sets*: the problem is still a matrix one, but the integrals are calculated, overlap is kept, and the matrix depends on its own solutions.
