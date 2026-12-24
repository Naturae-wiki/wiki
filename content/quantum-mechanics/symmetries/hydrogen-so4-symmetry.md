---
id: quantum-mechanics/symmetries/hydrogen-so4-symmetry
title: Hidden SO(4) symmetry of hydrogen
summary: The extra conserved Runge-Lenz vector that explains the accidental degeneracy of hydrogen levels.
prerequisites:
  - quantum-mechanics/three-dimensional-problems/hydrogen-atom
  - quantum-mechanics/symmetries/degeneracy-and-symmetry
tags: [quantum-mechanics, hydrogen, runge-lenz-vector, so4, degeneracy]
aliases: [simmetria SO(4) dell'atomo di idrogeno, vettore di Runge-Lenz quantistico]
references:
  - title: Laplace–Runge–Lenz vector
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Laplace%E2%80%93Runge%E2%80%93Lenz_vector
    license: CC-BY-SA-4.0
    note: Checked the need for a Hermitian ordering, the invariant with values n^2-1, the n^2 states per level and the work of Pauli (1926), Fock (1935) and Bargmann (1936).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Rotational symmetry explains why the $2\ell+1$ states of hydrogen with the same $\ell$ have equal energies. It does not explain why the 2s and 2p states, which no rotation can connect, are also degenerate. By the reasoning on the page on [degeneracy and symmetry](degeneracy-and-symmetry.md), such a regularity suggests a larger symmetry that has been overlooked. Here it can be found explicitly. The $1/r$ potential has a second conserved vector besides the angular momentum, and the two together give all the energy levels by pure algebra.

## The idea in words

A classical planet moves on an ellipse that does not turn: its long axis keeps the same direction for ever. In a general central force the orbit is a rosette whose axis rotates. The fixed axis is a special property of the $1/r$ potential, and it is expressed by the [Runge-Lenz vector](../../mechanics/gravitation-and-central-forces/runge-lenz-vector.md), which points along the axis towards the point of closest approach.

The classical energy depends only on the length of the long axis. Orbits with the same axis but different widths, from a circle to a needle, have the same energy and different angular momenta. In quantum mechanics the corresponding statement is that states with the same $n$ and different $\ell$ have the same energy. The Runge-Lenz vector becomes an operator that turns one into the other.

![Left: three Kepler ellipses of equal energy with eccentricities 0, 0.6 and 0.9; triangles mark the points of closest approach. Right: the nine hydrogen states with n = 3 form a square grid in the plane of m and q, the eigenvalues of L_z and K_z in units of ħ; the values of ℓ present in each column are listed below](../../../figures/quantum-mechanics/symmetries/hydrogen-so4-multiplet.svg)

## Precise statement

As on the page on the [hydrogen atom](../three-dimensional-problems/hydrogen-atom.md), let $\mu$ be the reduced mass and $a$ the Bohr radius. Write $k=e^2/4\pi\varepsilon_0$, in $\mathrm{J\,m}$, so that $a=\hbar^2/\mu k$ and

$$
H=\frac{p^2}{2\mu}-\frac kr .
$$

Here $\vec p$, $\vec r$ and $\vec L=\vec r\times\vec p$ are operators, and $\vers r=\vec r/r$. The classical vector $\vec p\times\vec L-\mu k\,\vers r$ is not Hermitian when $\vec p$ and $\vec L$ do not commute. The quantum **Runge-Lenz vector** is its Hermitian version,

$$
\vec A=\tfrac12\big(\vec p\times\vec L-\vec L\times\vec p\big)-\mu k\,\vers r ,
$$

with units $\mathrm{kg^2\,m^3\,s^{-2}}$. It has these properties:

$$
[H,\vec A]=0,\qquad \vec L\cdot\vec A=\vec A\cdot\vec L=0,\qquad A^2=\mu^2k^2+2\mu H\,(L^2+\hbar^2),
$$

$$
[L_i,A_j]=\mathrm i\hbar\sum_k\epsilon_{ijk}A_k,\qquad [A_i,A_j]=-2\mathrm i\hbar\mu H\sum_k\epsilon_{ijk}L_k ,
$$

where the indices run over $x,y,z$ and $\epsilon_{ijk}$ is $+1$ for $xyz$ and its cyclic orders, $-1$ for the other orders of three different indices and $0$ if two are equal. The first commutator in the second line only says that $\vec A$ is a vector.

## Why the vector is conserved

Let $\vec b=\vec r/r^3$. Since $[f(\vec r),\vec p]=\mathrm i\hbar\nabla f$, we have $[H,\vec p]=[-k/r,\vec p]=\mathrm i\hbar k\,\vec b$. Since $[H,\vec L]=0$,

$$
\big[H,\tfrac12(\vec p\times\vec L-\vec L\times\vec p)\big]=\frac{\mathrm i\hbar k}2\,(\vec b\times\vec L-\vec L\times\vec b) .
$$

For the other term, $[p_j,x_i/r]=-\mathrm i\hbar T_{ij}$ with $T_{ij}=\delta_{ij}/r-x_ix_j/r^3$. Therefore

$$
\Big[\frac{p^2}{2\mu},\mu k\frac{x_i}r\Big]=-\frac{\mathrm i\hbar k}2\sum_j(p_jT_{ij}+T_{ij}p_j) .
$$

Expanding the double product, $\vec b\times\vec L=r^{-3}\,\vec r\times(\vec r\times\vec p)=r^{-3}\big(\vec r\,(\vec r\cdot\vec p)-r^2\vec p\big)$, whose component $i$ is $-\sum_jT_{ij}p_j$. Its Hermitian conjugate, $-\vec L\times\vec b$, has component $-\sum_jp_jT_{ij}$. So the last expression is $\frac{\mathrm i\hbar k}2(\vec b\times\vec L-\vec L\times\vec b)_i$, the same as the first commutator. They cancel in $[H,\vec A]$. The cancellation needs the exact form of the $1/r$ force.

## The square of the vector

From $\vec L\times\vec p=-\vec p\times\vec L+2\mathrm i\hbar\vec p$, the first part of $\vec A$ is $\vec C=\vec p\times\vec L-\mathrm i\hbar\vec p=-\vec L\times\vec p+\mathrm i\hbar\vec p$. Multiply the second form by the first. The terms with one factor $\mathrm i\hbar$ vanish because $\vec p\times\vec p=0$, and

$$
C^2=-(\vec L\times\vec p)\cdot(\vec p\times\vec L)+\hbar^2p^2=p^2L^2+\hbar^2p^2 ,
$$

where $\vec L\cdot\vec p=0$ was used. Next, $\vers r\cdot\vec C=L^2/r-\mathrm i\hbar\,\vers r\cdot\vec p$, and adding its conjugate gives

$$
\vers r\cdot\vec C+\vec C\cdot\vers r=\frac{2L^2}r+\mathrm i\hbar\,(\vec p\cdot\vers r-\vers r\cdot\vec p)=\frac{2L^2}r+\hbar^2\,\nabla\cdot\vers r=\frac2r(L^2+\hbar^2) .
$$

Then $A^2=C^2-\mu k(\vers r\cdot\vec C+\vec C\cdot\vers r)+\mu^2k^2=\big(p^2-2\mu k/r\big)(L^2+\hbar^2)+\mu^2k^2$, which is the stated formula. The commutator $[A_i,A_j]$ is found in the same way with more terms; its classical analogue has the same form.

## Energy levels from algebra

Consider the space of bound states of one energy $E<0$. There $H$ is the number $E$, and we can rescale:

$$
\vec K=\frac{\vec A}{\sqrt{-2\mu E}},\qquad [K_x,K_y]=\mathrm i\hbar L_z,\qquad [L_x,K_y]=\mathrm i\hbar K_z\quad\text{and cyclic} .
$$

$\vec K$ has the units of angular momentum. Now form

$$
\vec M=\tfrac12(\vec L+\vec K),\qquad \vec N=\tfrac12(\vec L-\vec K) .
$$

From the commutators, $[M_x,M_y]=\tfrac14\mathrm i\hbar(L_z+K_z+K_z+L_z)=\mathrm i\hbar M_z$, and likewise for $\vec N$, while $[M_i,N_j]=0$. These are two independent [angular momentum algebras](../angular-momentum/angular-momentum-algebra.md). So $M^2$ has eigenvalues $\hbar^2j(j+1)$ and $N^2$ has $\hbar^2j'(j'+1)$, with $j,j'=0,\tfrac12,1,\dots$ Because $\vec L\cdot\vec K=0$, $M^2=N^2=\tfrac14(L^2+K^2)$, hence $j'=j$.

Dividing the formula for $A^2$ by $-2\mu E$ gives $K^2=-\mu k^2/2E-L^2-\hbar^2$. Therefore

$$
-\frac{\mu k^2}{2E}=L^2+K^2+\hbar^2=4M^2+\hbar^2=\hbar^2\big(4j(j+1)+1\big)=\hbar^2(2j+1)^2 .
$$

With $n=2j+1=1,2,3,\dots$

$$
E_n=-\frac{\mu k^2}{2\hbar^2n^2}
$$

which is the hydrogen spectrum, without a differential equation. The algebra gives the allowed values; that every $n$ occurs, and with a single family of states, is confirmed by the wave functions.

**Degeneracy.** The states of a level are labelled by the eigenvalues $\hbar m_M$ of $M_z$ and $\hbar m_N$ of $N_z$, each with $2j+1=n$ values. There are $n^2$ states, and they form one irreducible family: the operators $\vec M$ and $\vec N$ connect them all. Since $\vec L=\vec M+\vec N$, the rule for adding two angular momenta gives $\ell=0,1,\dots,2j$, that is $\ell=0,\dots,n-1$, each once.

**The name.** In four dimensions there are six independent planes of rotation. The components of $\vec L$ generate the rotations in the planes of $x,y,z$, and $K_x,K_y,K_z$ generate those that mix each axis with a fourth one. The six commutators above are those of the group SO(4) of rotations in four dimensions. This is not a rotation of physical space. Vladimir Fock showed in 1935 that the momentum wave functions of the bound states can be mapped onto a sphere in four dimensions, where the symmetry becomes visible.

## Worked example: the level n = 2

Here $j=\tfrac12$ and $E_2=-13.598/4=-3.400\unit{eV}$. There are $2\times2=4$ states, which combine into $\ell=0$ (one state, 2s) and $\ell=1$ (three states, 2p).

The rescaling factor is $\sqrt{-2\mu E_n}=\hbar/(na)$. Applying $A_z$ to the explicit wave functions gives

$$
A_z\,\psi_{200}=\frac{\hbar^2}{2a}\,\psi_{210},\qquad A_z\,\psi_{210}=\frac{\hbar^2}{2a}\,\psi_{200} ,
$$

so $K_z$ exchanges the two states with factor $\hbar$. Its eigenstates are $(\psi_{200}\pm\psi_{210})/\sqrt2$, with $q=\pm1$, where $\hbar q$ is the eigenvalue of $K_z$. They are lopsided: with $\langle\psi_{200}|z|\psi_{210}\rangle=-3a$, their mean positions are $\langle z\rangle=\mp3a=\mp0.159\unit{nm}$. The sign agrees with the classical picture. $\vec A$ points to the closest approach, and the planet spends most of its time on the opposite side.

In a weak electric field along $z$ these are the states that acquire an energy proportional to the field, which is the linear [Stark effect](../../atomic-molecular-optical-physics/one-electron-atoms/stark-effect.md). It exists because 2s and 2p are degenerate.

## Checks

**Ground state.** For $n=1$, $j=0$ and both $\vec L$ and $\vec K$ must give zero. Indeed $A^2=\mu^2k^2+2\mu E_1\hbar^2=0$ when $L^2=0$, since $2\mu E_1=-\mu^2k^2/\hbar^2$.

**Counting.** For $n=3$, $j=1$: $3\times3=9=1+3+5$.

**Classical limit.** For $L\gg\hbar$ the term $\hbar^2$ is negligible and $A^2=\mu^2k^2+2\mu EL^2$. With $|\vec A|=\mu k\,\varepsilon$, where $\varepsilon$ is the eccentricity, this is the Kepler relation $\varepsilon^2=1+2EL^2/\mu k^2$.

**Dimensions.** $\hbar^2/a$ has units $\mathrm{J^2\,s^2/m}=\mathrm{kg^2\,m^3\,s^{-2}}$, those of $\vec A$.

## Common mistakes and limits

- **Looking for states with definite $\ell$ and definite $K_z$.** $L^2$ and $K_z$ do not commute. One chooses either $\ell,m$ or $m_M,m_N$. Both bases span the same level.
- **Taking $\vec M$ and $\vec N$ for spins.** They are combinations of orbital operators; half-integer $j$ is allowed because only $\vec L=\vec M+\vec N$ must have integer values.
- **Extending the result to other atoms.** Screening by inner electrons changes the $1/r$ form, $\vec A$ is no longer conserved and $\ell$ matters.
- **Taking the degeneracy as exact in nature.** Relativistic and spin effects, collected in the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md), split the levels slightly.
- **Using $\vec K$ for $E>0$.** The square root is then imaginary. For ionized states the group is that of the [Lorentz transformations](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md) instead of SO(4), and no quantization follows.

## Connections

Wolfgang Pauli used this method in 1926 to obtain the hydrogen levels from matrix mechanics, before Schrödinger's equation was available. Valentine Bargmann identified the SO(4) algebra in 1936. The operators $M^2$ and $N^2$ are examples of [Casimir operators](../../algebra/lie-groups-and-lie-algebras/casimir-operators.md), and the split of SO(4) into two copies of the algebra of [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md) is special to four dimensions. The isotropic harmonic oscillator is the other classic case of a hidden symmetry: there the group is SU(3), and the classical orbits are also closed ellipses.
