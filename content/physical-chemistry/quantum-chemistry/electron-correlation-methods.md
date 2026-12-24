---
id: physical-chemistry/quantum-chemistry/electron-correlation-methods
title: "Electron correlation methods"
summary: "What a single determinant misses, and the configuration interaction, perturbation and coupled-cluster methods that recover it."
prerequisites: [physical-chemistry/quantum-chemistry/roothaan-equations-and-basis-sets]
tags: [quantum-chemistry, electron-correlation, configuration-interaction, perturbation-theory, coupled-cluster]
aliases: ["Correlazione elettronica", "Metodi post-Hartree-Fock", "Interazione di configurazione"]
references:
  - title: "Diagrammatic Simplification of Linearized Coupled Cluster Theory"
    author: "Kevin Carter-Fenk"
    url: "https://arxiv.org/abs/2504.12198"
    license: "CC-BY-4.0"
    note: "Exponential form of the coupled-cluster state, doubles operator, CI with doubles not size-consistent, role of the quadratic term, static correlation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two electrons repel each other, so when one is near the left nucleus of a hydrogen molecule the other is more often found near the right one. A Slater determinant with both electrons in the same orbital knows nothing of this: each electron sees only the average cloud of the other. The energy lost in this way is small compared with the total, but it is as large as the energies of chemistry.

The remedy starts from a by-product. The [Roothaan equations](roothaan-equations-and-basis-sets.md) in a basis of $M$ functions give $M$ orbitals, and only the lowest $N/2$ are occupied. The empty ones can be used to build other determinants, and a mixture of determinants lets the electrons avoid each other. The methods on this page differ in how they choose the mixture.

## What is missing

The **correlation energy** is

$$
E_\text c=E_\text{exact}-E_\text{HF},
$$

where $E_\text{exact}$ is the exact non-relativistic energy with fixed nuclei and $E_\text{HF}$ the Hartree-Fock limit. In a finite basis both terms are taken in that basis. For a ground state $E_\text c\le0$, by the variational principle. We use hartrees, $1\,E_\text h=2625.5\unit{kJ/mol}$.

For $\mathrm{H_2}$ at its equilibrium distance the two energies are about $-1.1746$ and $-1.1335\,E_\text h$, so $E_\text c\approx-0.041\,E_\text h$, or $-108\unit{kJ/mol}$: one pair of electrons is enough to change a bond energy by a quarter.

It is useful to separate two situations.

- **Dynamic correlation**: electrons dodge each other at short range. One determinant dominates, and a great many others enter with small weights.
- **Static correlation**: two or more determinants are nearly equal in energy and enter with similar weights, as when a bond is broken. One determinant is then a wrong starting point.

There is no sharp border between the two.

## Configuration interaction

Let $\Phi_0$ be the Hartree-Fock determinant, with occupied orbitals $i,j$ and empty orbitals $a,b$. Moving one electron from $i$ to $a$ gives a single excitation $\Phi_i^a$, moving two gives a double excitation $\Phi_{ij}^{ab}$, and so on. **Configuration interaction** (CI) writes

$$
\Psi=c_0\Phi_0+\sum c_i^a\Phi_i^a+\sum c_{ij}^{ab}\Phi_{ij}^{ab}+\dots
$$

and finds the pure numbers $c$ by diagonalising the full Hamiltonian $H$ in this set. With all excitations it is **full CI**, exact within the basis. Its cost explodes. For water in the 6-31G basis, five electrons of each spin in 13 orbitals give $\binom{13}{5}^2=1\,656\,369$ determinants, before using symmetry.

Which excitations matter most? $H$ contains at most two-electron operators, so $\Phi_0$ couples only to singles and doubles. The coupling to singles vanishes for converged Hartree-Fock orbitals: $\langle\Phi_i^a|H|\Phi_0\rangle$ is the element $F_{ai}$ of the Fock matrix, which is zero when the orbitals diagonalise it (**Brillouin's theorem**). Doubles therefore come first. Keeping only them is CID; adding singles, which couple through the doubles, is CISD.

## Worked example: two determinants for hydrogen

In a minimal basis $\mathrm{H_2}$ has a bonding orbital 1 and an antibonding orbital 2. Symmetry excludes the single excitation, which has the wrong parity. Full CI mixes $\Phi_0=(1)^2$ with $\Phi_\text D=(2)^2$ only:

$$
H=\begin{pmatrix}E_0&K\\K&E_0+D\end{pmatrix},
$$

with $K=(12|12)$ the exchange integral between the two orbitals and $D$ the energy needed to promote both electrons. The lower eigenvalue is $E_0+E_\text c$, with

$$
E_\text c=\frac D2-\sqrt{\frac{D^2}4+K^2}.
$$

With STO-3G functions at $R=1.4\,a_0$, the integrals give $E_0=-1.1167$, $D=1.5773$ and $K=0.1813$, all in hartree. Then

$$
E_\text c=0.7886-\sqrt{0.6220+0.0329}=-0.0206\,E_\text h=-54\unit{kJ/mol}.
$$

The state is $0.994\,\Phi_0-0.113\,\Phi_\text D$, so the second determinant has a weight of only $1.3\,\%$. The minus sign has a meaning. The product $\psi_1(1)\psi_1(2)$ is positive everywhere, while $\psi_2(1)\psi_2(2)$ is positive when both electrons are near the same nucleus and negative when they are near opposite ones. Subtracting it lowers the probability of finding them together.

The minimal basis recovers half of the true $E_\text c$, since one antibonding orbital allows avoidance only from left to right. Avoidance around the axis needs $p$ functions. Correlated calculations require larger bases than Hartree-Fock ones.

## Perturbation theory

If the correction is small, one can expand in it. **Møller-Plesset theory** takes as unperturbed operator the sum of the Fock operators, whose eigenvalues are sums of orbital energies. The first order returns $E_\text{HF}$. The second order (MP2) contains only doubles, again by Brillouin's theorem. For a closed shell and real orbitals,

$$
E^{(2)}=\sum_{ij}^\text{occ}\sum_{ab}^\text{empty}\frac{(ia|jb)\,[\,2(ia|jb)-(ib|ja)\,]}{\varepsilon_i+\varepsilon_j-\varepsilon_a-\varepsilon_b}.
$$

For minimal-basis hydrogen a single term remains. With $\varepsilon_1=-0.5782$ and $\varepsilon_2=0.6703$,

$$
E^{(2)}=\frac{K^2}{2(\varepsilon_1-\varepsilon_2)}=-\frac{0.03285}{2.4969}=-0.0132\,E_\text h ,
$$

which is $64\,\%$ of the full CI value for one simple sum. MP2 is not variational: nothing prevents it from going below the exact energy. The denominators also give a warning. If an empty orbital comes close to an occupied one, the terms grow without limit.

## Size consistency and coupled cluster

Take two hydrogen molecules so far apart that they do not interact. The correlation energy must double. CID fails this test. If each molecule is excited with amplitude $t$, the pair is excited *simultaneously* with amplitude $t^2$. That is a quadruple excitation, and CID has left it out.

For $n$ distant molecules, let $\Phi_0$ couple to $n$ doubles, each with element $K$ and energy $D$. Only their symmetric combination matters, and its coupling is $\sqrt n\,K$:

$$
E_\text c^\text{CID}(n)=\frac D2-\sqrt{\frac{D^2}4+nK^2}.
$$

For large $n$ this grows as $\sqrt n$ and not as $n$. With the numbers above, CID recovers $98.8\,\%$ of the correlation energy for two molecules, $90.6\,\%$ for ten and $57.8\,\%$ for a hundred.

**Coupled cluster** theory repairs this with an exponential:

$$
\Psi=e^{T}\Phi_0=\Big(1+T+\tfrac12T^2+\dots\Big)\Phi_0,\qquad T=T_1+T_2+\dots
$$

where $T_2$ creates all double excitations, each with its amplitude. If two fragments do not interact, $T=T_A+T_B$ and $e^{T}=e^{T_A}e^{T_B}$: the state is a product, and the energies add. The term $\frac12T_2^2$ supplies the missing simultaneous excitations without new unknowns.

For one hydrogen molecule set $\Psi=\Phi_0+t\,\Phi_\text D$. Projecting $H\Psi=E\Psi$ on the two determinants gives $E_\text c=Kt$ and

$$
K+Dt-Kt^2=0,\qquad t=\frac{D-\sqrt{D^2+4K^2}}{2K}=-0.1134 ,
$$

hence $E_\text c=-0.0206\,E_\text h$, the full CI value. With the exponential, $n$ distant molecules have the same $t$ each and exactly $n$ times this energy.

CCSD keeps $T_1$ and $T_2$. CCSD(T) adds the triples by perturbation theory, and in large bases it is a common reference for molecules near equilibrium.

![Left: energy of the hydrogen molecule against distance in the 6-31G basis. The Hartree-Fock curve (dashed) rises far above the energy of two separate atoms (thin dotted line), full CI (solid) tends to it, and second-order perturbation theory (dotted) is good near the minimum but turns down and falls below the exact curve at large distance. Right: share of the correlation energy recovered for n distant molecules, constant for coupled cluster and decreasing for CI with doubles.](../../../figures/physical-chemistry/quantum-chemistry/correlation-dissociation-and-size.svg)

## Comparing the methods

| Method | Variational | Size-consistent | Cost grows as |
|---|---|---|---|
| MP2 | no | yes | $M^5$ |
| CISD | yes | no | $M^6$ |
| CCSD | no | yes | $M^6$ |
| CCSD(T) | no | yes | $M^7$ |
| full CI | yes | yes | faster than any power |

The exponents describe conventional algorithms when molecule and basis grow together. Doubling the size multiplies the cost of CCSD(T) by $2^7=128$. "Size-consistent" assumes that $\Phi_0$ itself separates correctly.

## Check: pulling the molecule apart

As $R$ grows, the bonding and antibonding orbitals become degenerate and $D$ becomes small. In the minimal basis the weights of the two determinants go from $0.987$ and $0.013$ at $1.4\,a_0$ to $0.678$ and $0.322$ at $4\,a_0$, and to $0.500$ each at $10\,a_0$. This is static correlation. The equal mixture is what cancels the spurious terms with both electrons on one atom.

In the 6-31G basis two hydrogen atoms have energy $-0.9965\,E_\text h$. At $10\,a_0$ full CI gives $-0.9965$, Hartree-Fock $-0.7481$, and MP2 $-1.0379$, below the exact value and still falling.

## Common mistakes and limits

- **Calling all repulsion "correlation".** Hartree-Fock includes the average repulsion. $E_\text c$ is only what the average misses.
- **Forgetting exchange.** Electrons of equal spin already avoid each other in a determinant. Most of what is missing concerns opposite spins.
- **Using single-reference methods for broken bonds.** MP2 fails there, and CCSD(T) may fail too. One starts instead from several determinants with orbitals optimised for the mixture (multiconfigurational methods).
- **Refining the method in a small basis.** Full CI in STO-3G is exact for the wrong problem. Method and basis must improve together.

## Connections

These methods use the orbitals and integrals of the [Roothaan equations](roothaan-equations-and-basis-sets.md) and correct the defect found in the [Hartree-Fock method](../../atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method.md). The mixture of two determinants is the molecular counterpart of adding ionic and covalent terms for the [hydrogen molecule](../../atomic-molecular-optical-physics/molecules/hydrogen-molecule.md). *Density functional theory* takes another road, with correlation included through the electron density. Reliable *potential energy surfaces*, above all near transition states, depend on treating correlation well.
