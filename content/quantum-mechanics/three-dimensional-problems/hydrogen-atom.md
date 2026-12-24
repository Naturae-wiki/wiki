---
id: quantum-mechanics/three-dimensional-problems/hydrogen-atom
title: Hydrogen atom
summary: Bound states of an electron in a Coulomb potential, with energy levels set by the principal quantum number.
prerequisites:
  - quantum-mechanics/three-dimensional-problems/central-potentials
tags: [quantum-mechanics, hydrogen, coulomb-potential, bound-states, atomic-orbitals]
aliases: [atomo di idrogeno]
references:
  - title: Hydrogen atom
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hydrogen_atom
    license: CC-BY-SA-4.0
    note: Checked the Laguerre degree, quantum numbers, n-only energies, most probable radius of the ground state, Pauli's 1926 solution, neglected fine structure and Lamb shift.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hydrogen consists of one proton and one electron, held together by their electric attraction. It is the only neutral atom whose Schrödinger equation can be solved exactly, and its solution provides the language used for all the others: shells, orbitals, s and p states. The calculation explains why the atom has a definite size, why it does not collapse, and why its spectrum consists of sharp lines.

## The idea in words

Classically nothing prevents the electron from approaching the proton as closely as it likes, gaining an unlimited amount of energy. Quantum mechanics sets a price. An electron confined within a distance $r$ has a momentum of order $\hbar/r$ and a kinetic energy of order $\hbar^2/(2\mu r^2)$. The attraction grows only as $1/r$. At small distances the cost wins, and the atom settles at the radius where the sum of the two energies is smallest.

Above this ground state there are others. The electron is a wave trapped in the funnel of the Coulomb potential, and only certain waves fit. Higher waves extend further out, where the attraction is weaker, so the levels crowd together towards the energy at which the electron is free.

## Precise statement

Let $\mu=m_\text em_\text p/(m_\text e+m_\text p)$ be the reduced mass of electron and proton, $e$ the elementary charge and $\varepsilon_0$ the vacuum permittivity. The potential energy at separation $r$ is

$$
V(r)=-\frac{e^2}{4\pi\varepsilon_0r}
$$

The natural length is the **Bohr radius**

$$
a=\frac{4\pi\varepsilon_0\hbar^2}{\mu e^2}
$$

With $\mu$ replaced by $m_\text e$ it is $a_0=0.052918\unit{nm}$. The motion of the proton makes $a$ larger by a factor $1.000545$. The bound states are labelled by three integers: the **principal quantum number** $n=1,2,3,\dots$, the orbital quantum number $\ell=0,1,\dots,n-1$ and the magnetic quantum number $m=-\ell,\dots,\ell$. Their energies are

$$
E_n=-\frac{\hbar^2}{2\mu a^2}\,\frac1{n^2}=-\frac{\mu e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\,\frac1{n^2}=-\frac{13.598\unit{eV}}{n^2}
$$

and their wave functions are

$$
\psi_{n\ell m}=R_{n\ell}(r)\,Y_\ell^m(\theta,\varphi),\qquad
R_{n\ell}=\sqrt{\Big(\frac2{na}\Big)^3\frac{(n-\ell-1)!}{2n\,(n+\ell)!}}\;e^{-x/2}\,x^\ell\,L_{n-\ell-1}^{(2\ell+1)}(x),\quad x=\frac{2r}{na}
$$

where $Y_\ell^m$ are [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) and $L_k^{(\alpha)}$ are the associated [Laguerre polynomials](../../differential-equations/special-functions/laguerre-polynomials.md) of degree $k$. The state $n=1$, $\ell=0$ is called 1s, the state $n=2$, $\ell=1$ is called 2p, and so on.

## Derivation

**Radial equation.** The potential is [central](central-potentials.md), so $R=u/r$ and $u$ satisfies the radial equation. Multiply it by $-2\mu/\hbar^2$. By the definition of $a$, $2\mu e^2/(4\pi\varepsilon_0\hbar^2)=2/a$. For a bound state $E<0$, and we set $\kappa=\sqrt{-2\mu E}/\hbar$, so that

$$
u''=\left[\frac{\ell(\ell+1)}{r^2}-\frac2{ar}+\kappa^2\right]u
$$

**Dimensionless form.** Let $x=2\kappa r$ and $\lambda=1/(\kappa a)$. Dividing by $4\kappa^2$,

$$
\frac{\dd^2u}{\dd x^2}=\left[\frac{\ell(\ell+1)}{x^2}-\frac\lambda x+\frac14\right]u
$$

**Behaviour at the two ends.** Near the origin $u\sim x^{\ell+1}$, as for every central potential of this kind. For large $x$ the equation tends to $u''=u/4$, whose acceptable solution decays as $e^{-x/2}$. We take both factors out by writing $u=x^{\ell+1}e^{-x/2}w(x)$. Substitution gives

$$
x\,w''+(2\ell+2-x)\,w'+(\lambda-\ell-1)\,w=0
$$

**Power series.** Insert $w=\sum_jc_jx^j$. The coefficient of $x^j$ receives $(j+1)j\,c_{j+1}$ from the first term, $(2\ell+2)(j+1)c_{j+1}-jc_j$ from the second and $(\lambda-\ell-1)c_j$ from the third. Hence

$$
c_{j+1}=\frac{j+\ell+1-\lambda}{(j+1)(j+2\ell+2)}\,c_j
$$

**Quantization.** If the series never ends, then $c_{j+1}/c_j\to1/j$ for large $j$, as in the series of $e^x$. Then $u$ would grow like $e^{x/2}$, which is not normalizable. The series must stop, so the numerator vanishes at some $j=k$, a non-negative integer. This requires

$$
\lambda=k+\ell+1\equiv n
$$

So $\lambda$ is an integer $n\ge\ell+1$. From $\lambda=1/(\kappa a)$ we get $\kappa=1/(na)$ and $E=-\hbar^2\kappa^2/2\mu$, which is the stated $E_n$. The polynomial $w$, of degree $k=n-\ell-1$, satisfies the equation of the associated Laguerre polynomial $L_{n-\ell-1}^{(2\ell+1)}$. The prefactor of $R_{n\ell}$ follows from $\int_0^\infty R_{n\ell}^2\,r^2\,\dd r=1$.

**Degeneracy.** The energy depends only on $n$. For each $n$ there are $n$ values of $\ell$ with $2\ell+1$ values of $m$ each, in total

$$
\sum_{\ell=0}^{n-1}(2\ell+1)=n^2
$$

states, or $2n^2$ when the two spin states of the electron are counted. The degeneracy in $m$ is common to all central potentials. The one in $\ell$ is special to the $1/r$ potential, and its origin is the subject of *Hidden SO(4) symmetry of hydrogen*.

![Left: hydrogen levels for n = 1 to 4 sorted by ℓ; levels of equal n and different ℓ have equal energy, and each bar stands for the number of states written below its column. Right: radial probability densities of the 1s, 2s and 2p states, with triangles at the mean distances 1.5, 6 and 5 Bohr radii](../../../figures/quantum-mechanics/three-dimensional-problems/hydrogen-levels-and-radial-densities.svg)

## Worked example: where is the electron?

The first radial functions are

$$
R_{10}=\frac{2}{a^{3/2}}\,e^{-r/a},\qquad
R_{20}=\frac{1}{2\sqrt2\,a^{3/2}}\Big(2-\frac ra\Big)e^{-r/2a},\qquad
R_{21}=\frac{1}{2\sqrt6\,a^{3/2}}\,\frac ra\,e^{-r/2a}
$$

**Most probable distance.** In the ground state the probability per unit distance is $P(r)=r^2R_{10}^2=4r^2e^{-2r/a}/a^3$. Its derivative is proportional to $2r(1-r/a)e^{-2r/a}$, which vanishes at $r=a$. The Bohr orbit survives as the most probable distance.

**Mean distance.** With $\int_0^\infty r^3e^{-2r/a}\,\dd r=3!\,(a/2)^4$ we find $\langle r\rangle=\tfrac32a=0.0794\unit{nm}$. The mean exceeds the most probable value because the density has a long tail.

**Probabilities.** Integrating $P$ by parts, the probability of finding the electron beyond a distance $r$ is $e^{-2s}(1+2s+2s^2)$ with $s=r/a$. At $s=1$ this is $0.677$, so the electron is inside the Bohr radius only $32\%$ of the time. A sphere containing $90\%$ of the probability has radius $2.66\,a=0.141\unit{nm}$.

**A spectral line.** The transition from $n=2$ to $n=1$ releases $13.598\,(1-\tfrac14)=10.199\unit{eV}$, a photon of wavelength $121.6\unit{nm}$, the first line of the Lyman series in the ultraviolet.

## Checks

**Energy balance.** For any state $\langle1/r\rangle=1/(n^2a)$. Then $\langle V\rangle=-(\hbar^2/\mu a)/(n^2a)=2E_n$, and the mean kinetic energy is $E_n-2E_n=-E_n$. This agrees with the classical relation for circular orbits.

**The estimate from the first section.** Minimizing $\hbar^2/2\mu r^2-e^2/4\pi\varepsilon_0r$ gives $r=a$ and energy $-\hbar^2/2\mu a^2$. The exact agreement is a coincidence, since the estimate was only meant to give orders of magnitude.

**Dimensions.** $e^2/4\pi\varepsilon_0$ has units $\mathrm{J\,m}$, so $a$ has units $\mathrm{J^2\,s^2/(kg\,J\,m)}=\mathrm m$.

**Relativity.** The typical speed is $\alpha c$, where $\alpha\approx1/137$ is the fine-structure constant and $c$ the speed of light. Corrections to the energies are of relative order $\alpha^2\approx5\times10^{-5}$, which justifies the non-relativistic treatment as a first step.

## Common mistakes

- **Picturing orbits.** A stationary state has no trajectory. In s states the orbital angular momentum is zero, which no circular orbit can reproduce.
- **Confusing two densities.** The density per unit volume $|\psi_{100}|^2$ is largest at the nucleus. The density per unit distance $P(r)$ vanishes there, because a thin shell of small radius has little volume.
- **Taking $n$ as the number of nodes.** The radial function has $n-\ell-1$ nodes at $r>0$. The 2s function has one, at $r=2a$, and the 2p function has none.
- **Extending the $\ell$ degeneracy to other atoms.** In sodium, for example, the inner electrons screen the nucleus. The potential is no longer $1/r$, and the levels depend on $\ell$.
- **Forgetting the continuum.** The bound states alone are not a complete set. States with $E>0$ describe an ionized atom.

## Limits and connections

The model treats the proton as a point charge and ignores spin and relativity. Spin and relativity together split the levels with $n\ge2$ into a [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md). The interaction with the quantized electromagnetic field adds the much smaller [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md). For an ion with one electron and nuclear charge $Ze$, replace $e^2$ by $Ze^2$: lengths shrink by a factor $Z$ and energies grow by $Z^2$.

The energies are those of the *Bohr model* of 1913, now without assumed orbits. Wolfgang Pauli obtained them in 1926 by an algebraic method based on the conserved [Runge-Lenz vector](../../mechanics/gravitation-and-central-forces/runge-lenz-vector.md). The hydrogen states are also the starting point for perturbation theory, for the approximate orbitals of heavier atoms and for the chemical bond.
