---
id: physical-chemistry/quantum-chemistry/roothaan-equations-and-basis-sets
title: "Roothaan equations and basis sets"
summary: "The Hartree-Fock method for molecules written as a matrix problem in a finite basis, with Slater and Gaussian functions."
prerequisites: [physical-chemistry/quantum-chemistry/huckel-method, atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method]
tags: [quantum-chemistry, hartree-fock, roothaan-equations, basis-sets, gaussian-functions, self-consistent-field]
aliases: ["Equazioni di Roothaan", "Equazioni di Roothaan-Hall", "Insiemi di base"]
references:
  - title: "FSIM: A Pedagogical and Extensible HPC Framework for the Hartree-Fock Method"
    author: "Mario Hernández Vera"
    url: "https://arxiv.org/abs/2510.24968"
    license: "CC-BY-4.0"
    note: "Roothaan equations with Fock, overlap and coefficient matrices, contracted Gaussians, product theorem, formal scaling of the two-electron integrals."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In an atom the Hartree-Fock equations can be solved on a grid, because spherical symmetry leaves only the distance from the nucleus as a variable. A molecule has no such symmetry, and its orbitals are functions of three coordinates with a sharp peak at each nucleus. The way out is to stop looking for unknown functions and look for unknown *numbers*: write each orbital as a combination of fixed, known functions, and let the variational principle find the coefficients.

This turns the integro-differential equations into a matrix equation, like that of the [Hückel method](huckel-method.md). There are three differences. All the electrons are included, the integrals are calculated and not fitted, and the matrix depends on the orbitals it is supposed to produce.

## The equations

Consider a closed-shell molecule with $N$ electrons in $N/2$ doubly occupied orbitals, with the nuclei fixed. On this page we use atomic units: lengths in bohr ($a_0=52.918\unit{pm}$) and energies in hartree ($E_\text h=27.211\unit{eV}=2625.5\unit{kJ/mol}$).

Choose $M$ real functions $\phi_1,\dots,\phi_M$, the **basis set**, and expand the orbitals:

$$
\psi_i=\sum_{\nu=1}^{M}C_{\nu i}\,\phi_\nu .
$$

The **Roothaan equations** for the coefficients are

$$
FC=SC\varepsilon ,
$$

where all matrices are $M\times M$. The columns of $C$ are the orbitals, $\varepsilon$ is the diagonal matrix of the orbital energies, and

$$
S_{\mu\nu}=\int\phi_\mu\phi_\nu\,\dd^3r,\qquad
F_{\mu\nu}=h_{\mu\nu}+\sum_{\lambda\sigma}P_{\lambda\sigma}\Big[(\mu\nu|\lambda\sigma)-\tfrac12(\mu\lambda|\nu\sigma)\Big].
$$

$S$ is the **overlap matrix**, a set of pure numbers. $F$ is the **Fock matrix**, an energy. Its first part $h_{\mu\nu}$ holds the kinetic energy and the attraction of all the nuclei. The second part contains the **two-electron integrals**

$$
(\mu\nu|\lambda\sigma)=\iint\frac{\phi_\mu(\vec r)\phi_\nu(\vec r)\,\phi_\lambda(\vec r')\phi_\sigma(\vec r')}{|\vec r-\vec r'|}\,\dd^3r\,\dd^3r'
$$

and the **density matrix**, which collects the occupied orbitals:

$$
P_{\lambda\sigma}=2\sum_{i=1}^{N/2}C_{\lambda i}C_{\sigma i}.
$$

The total energy, with $V_\text{nn}$ the repulsion between the nuclei, is

$$
E=\tfrac12\sum_{\mu\nu}P_{\mu\nu}(h_{\mu\nu}+F_{\mu\nu})+V_\text{nn}.
$$

## Where they come from

Start from the [Hartree-Fock equations](../../atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method.md), $\hat F\psi_i=\varepsilon_i\psi_i$, where $\hat F$ is the one-electron operator plus the direct and exchange terms.

1. **Insert the expansion:** $\sum_\nu C_{\nu i}\hat F\phi_\nu=\varepsilon_i\sum_\nu C_{\nu i}\phi_\nu$.
2. **Project.** Multiply by $\phi_\mu$ and integrate. The left side becomes $\sum_\nu F_{\mu\nu}C_{\nu i}$ and the right side $\varepsilon_i\sum_\nu S_{\mu\nu}C_{\nu i}$. For $\mu=1,\dots,M$ this is the matrix equation above.
3. **Write out $F$.** The density of the electrons is $2\sum_j\psi_j^2=\sum_{\lambda\sigma}P_{\lambda\sigma}\phi_\lambda\phi_\sigma$, so the direct term gives $\sum P_{\lambda\sigma}(\mu\nu|\lambda\sigma)$. Exchange acts only between electrons of the same spin, which are half of the total. It carries a minus sign, and the electron labels are swapped: $-\frac12\sum P_{\lambda\sigma}(\mu\lambda|\nu\sigma)$.

The same equations follow if one minimises $E$ over the coefficients with the orbitals kept orthonormal. So, for given $\phi_\mu$, they give the best determinant that the basis can express, provided the solution is the minimum and not another stationary point.

**Removing the overlap.** Basis functions on different atoms are not orthogonal, so this is a *generalised* eigenvalue problem. Define $C=S^{-1/2}C'$ and multiply from the left by $S^{-1/2}$. The result, $F'C'=C'\varepsilon$ with $F'=S^{-1/2}FS^{-1/2}$, is an ordinary one. It fails if some basis functions are almost linear combinations of others: $S$ then has eigenvalues close to zero.

**Iterating.** $F$ depends on $P$, and $P$ on $C$. One guesses $P$, builds $F$, diagonalises, computes a new $P$ and repeats until nothing changes. This is the self-consistent field cycle.

## Which functions: Slater or Gaussian

The natural choice is a **Slater function**, for an $s$ orbital $\sqrt{\zeta^3/\pi}\,e^{-\zeta r}$. It has a cusp at the nucleus and an exponential tail, as the exact hydrogen orbital does. With such functions, however, the two-electron integrals over three or four centres are slow to compute.

A **Gaussian function**, $(2\alpha/\pi)^{3/4}e^{-\alpha r^2}$, is wrong in both places: it is flat at the nucleus and dies too fast far away. It has one decisive virtue. The product of two Gaussians centred at $\vec A$ and $\vec B$ is one Gaussian centred between them,

$$
e^{-\alpha|\vec r-\vec A|^2}e^{-\beta|\vec r-\vec B|^2}=e^{-\frac{\alpha\beta}{\alpha+\beta}|\vec A-\vec B|^2}\,e^{-(\alpha+\beta)|\vec r-\vec P|^2},\qquad \vec P=\frac{\alpha\vec A+\beta\vec B}{\alpha+\beta},
$$

so a four-centre integral reduces to a two-centre one that has a closed form. The compromise is a **contracted Gaussian**: a sum of Gaussians with fixed coefficients, treated as a single basis function. Many easy integrals replace one difficult integral.

![Left: the hydrogen 1s orbital as a Slater function (solid), as a sum of three Gaussians (dashed) and as one Gaussian (dotted). Three Gaussians follow the curve well beyond about 0.5 bohr but miss the cusp at the nucleus. Right: Hartree-Fock energy of the hydrogen molecule in four bases of increasing quality. The energy falls towards a limit that stays above the measured value.](../../../figures/physical-chemistry/quantum-chemistry/slater-gaussian-and-h2-energies.svg)

## Naming the basis sets

- **Minimal**, such as STO-3G: one function for each orbital occupied in the free atom (complete subshells), each a sum of three Gaussians fitted to a Slater function. Water has 7 functions: $1s$, $2s$ and three $2p$ on oxygen, one $1s$ on each hydrogen.
- **Split valence**, such as 6-31G: one contraction of six Gaussians for a core orbital, and two functions, of three and one Gaussians, for each valence orbital. An orbital can then swell or shrink in the molecule. Water has $1+2\times4+2\times2=13$ functions.
- **Polarisation functions** have a higher $\ell$ than the occupied orbitals: $d$ on oxygen, $p$ on hydrogen. They let the density shift off the atom's centre into a bond.
- **Diffuse functions** have small exponents. They matter for anions and for weak interactions.

The number of distinct two-electron integrals grows as $M^4/8$. For $M=100$ it is already about $1.3\times10^7$. Large calculations avoid this formal growth by skipping negligible integrals.

## Worked example: hydrogen molecule in a minimal basis

Put the nuclei at $R=1.4\,a_0=74.1\unit{pm}$, with one STO-3G function on each atom ($\zeta=1.24$, the usual value for hydrogen in molecules). The integrals, in hartree except for $S_{12}$, are

$$
S_{12}=0.6593,\quad h_{11}=-1.1204,\quad h_{12}=-0.9584,
$$

$$
(11|11)=0.7746,\quad (11|22)=0.5697,\quad (12|12)=0.2970,\quad (11|12)=0.4441 .
$$

The molecule is symmetric, so the occupied orbital must be $\psi_1=(\phi_1+\phi_2)/\sqrt{2(1+S_{12})}$: symmetry has done the work of the iterations. Its one-electron energy is

$$
h_{\psi}=\frac{h_{11}+h_{12}}{1+S_{12}}=\frac{-2.0788}{1.6593}=-1.2528 ,
$$

and the repulsion of the two electrons in it is

$$
J=\frac{2(11|11)+2(11|22)+4(12|12)+8(11|12)}{4(1+S_{12})^2}=0.6746 .
$$

With $V_\text{nn}=1/1.4=0.7143$, the total is

$$
E=2h_\psi+J+V_\text{nn}=-2.5056+0.6746+0.7143=-1.1167 .
$$

The orbital energy is $\varepsilon_1=h_\psi+J=-0.5782$, that is $-15.7\unit{eV}$.

With 6-31G there are four functions, and symmetry no longer fixes the orbital. Starting from $P=0$, the energy after successive rounds is $-1.0741$, $-1.1254$, $-1.1267$, and then stable to four decimals.

## Checks

**A better basis lowers the energy.** At the same distance, a single Gaussian per atom (STO-1G, same $\zeta$) gives $-0.9753$, STO-3G $-1.1167$, 6-31G $-1.1267$, and 31 $s$ Gaussians on and between the nuclei $-1.1335$. The sequence settles towards the **Hartree-Fock limit**. The measured well depth of [the molecule](../../atomic-molecular-optical-physics/molecules/hydrogen-molecule.md), $4.75\unit{eV}$, puts the true energy near $-1-4.75/27.211=-1.1746$. The remaining $0.041\,E_\text h$, about $1.1\unit{eV}$, is not a fault of the basis.

**Energy differences need care.** The well depth is twice the energy of the atom minus the energy of the molecule, in the same basis:

| Basis | Atom ($E_\text h$) | Molecule ($E_\text h$) | Well depth (eV) |
|---|---|---|---|
| STO-3G | $-0.4666$ | $-1.1167$ | $4.99$ |
| 6-31G | $-0.4982$ | $-1.1267$ | $3.55$ |
| 31 $s$ functions | $-0.5000$ | $-1.1335$ | $3.64$ |

The poorest basis comes closest to the measured $4.75\unit{eV}$, by accident: its functions are tuned to the molecule and describe the atom badly.

## Common mistakes and limits

- **Taking a good number for a good method.** The first row of the table is right for the wrong reason. One should enlarge the basis and see whether the result settles.
- **Comparing total energies from different bases.** A reaction energy needs the same basis on both sides.
- **Expecting the basis to cure everything.** Even at the Hartree-Fock limit there is one determinant, without correlation.
- **Breaking bonds.** With both electrons forced into one orbital, $\mathrm{H_2}$ does not separate into two neutral atoms, whatever the basis.
- **Forgetting borrowed functions.** Two molecules close together use each other's functions, which lowers the energy and exaggerates weak attractions (basis set superposition error).

## Connections

The equations join the variational field of the [Hartree-Fock method](../../atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method.md) to the matrix language of the [Hückel method](huckel-method.md); neglecting overlap and replacing the integrals by parameters leads back to the latter. The empty orbitals that the diagonalisation gives for free are the raw material of *electron correlation methods*. Repeating the calculation for many positions of the nuclei gives *potential energy surfaces*.
